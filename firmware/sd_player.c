/* Core 0 owns FatFs and loads the immutable song buffer; core 1 owns USB. */
#include "sd_player.h"
#include "smf_player.h"
#ifdef ATARI_TRACKER
#include "tracker_telemetry.h"
static tracker_telemetry telemetry;
#endif
#include "pico/stdlib.h"
#include "otg_midi.h"
#include "usb_hcd.h"
#include "ff.h"
#include <stdatomic.h>
#include <string.h>
#define SONG_MAX (64u*1024u)
static uint8_t song[SONG_MAX];
static size_t size;
static unsigned slot;
static char selected_path[24];
#define MP_DIR_MAX 64
#define MP_DIR_SCAN_MAX 1024
/* FAT32 short aliases are stable within this snapshot; LFN is optional. */
typedef struct { char alias[13]; char label[33]; } Entry;
static Entry entries[MP_DIR_MAX];
static unsigned entry_count,dir_error;
static bool dir_truncated;
static atomic_uint state=ATOMIC_VAR_INIT(MP_IDLE),err=ATOMIC_VAR_INIT(0);
static atomic_bool stop=ATOMIC_VAR_INIT(false);
unsigned mp_state(void){return atomic_load_explicit(&state,memory_order_acquire);}
static void set(unsigned s){atomic_store_explicit(&state,s,memory_order_release);}
static void fail(unsigned e){atomic_store(&err,e);set(MP_ERROR);}
static bool can_select(void){return mp_state()!=MP_PLAYING&&mp_state()!=MP_LOADING;}
static void select_path(unsigned n,const char *name){
    memcpy(selected_path,"0:/MIDI/",8);
    strcpy(selected_path+8,name);
    slot=n;size=0;atomic_store(&err,0);set(MP_LOADING);
}
void mp_select(unsigned n){
    if(n<1||n>9||!can_select())return;
    char name[]="SONG1.MID";name[4]=(char)('0'+n);
    select_path(n,name);
}
bool mp_select_entry(unsigned n){
    if(!n||n>entry_count||dir_error||!can_select())return false;
    select_path(n,entries[n-1].alias);return true;
}
static char upper_ascii(char c){return c>='a'&&c<='z'?(char)(c-32):c;}
static bool midi_name(const char *name){
    const char *ext=strrchr(name,'.');
    if(!ext)return false;
    size_t n=strlen(ext);
    return (n==4||n==5)&&upper_ascii(ext[1])=='M'&&
        upper_ascii(ext[2])=='I'&&upper_ascii(ext[3])=='D'&&
        (n==4||upper_ascii(ext[4])=='I');
}
static bool safe_alias(const char *name){
    size_t n=strlen(name);
    if(!n||n>12||!strcmp(name,".")||!strcmp(name,".."))return false;
    for(size_t i=0;i<n;i++)if(name[i]=='/'||name[i]=='\\'||name[i]==':')return false;
    return true;
}
void mp_directory_refresh(void){
    entry_count=0;dir_error=0;dir_truncated=false;
    DIR dir;FILINFO info;
    FRESULT rc=f_opendir(&dir,"0:/MIDI");
    if(rc!=FR_OK){dir_error=(rc==FR_NO_PATH||rc==FR_NO_FILE)?1:2;return;}
    unsigned scanned=0;
    for(;scanned<MP_DIR_SCAN_MAX;scanned++){
        rc=f_readdir(&dir,&info);
        if(rc!=FR_OK){dir_error=2;break;}
        if(!info.fname[0])break;
        if((info.fattrib&(AM_DIR|AM_HID|AM_SYS))||!midi_name(info.fname))continue;
        const char *alias=info.fname;
#if FF_USE_LFN
        if(info.altname[0])alias=info.altname;
#endif
        if(!safe_alias(alias))continue;
        if(entry_count==MP_DIR_MAX){dir_truncated=true;break;}
        Entry *e=&entries[entry_count++];
        strcpy(e->alias,alias);
        size_t i=0;
        for(;i<32&&info.fname[i];i++){
            unsigned char c=(unsigned char)info.fname[i];
            e->label[i]=(c>=32&&c<=126)?(char)c:'?';
        }
        if(i==32&&info.fname[i])e->label[31]='~';
        e->label[i]=0;
    }
    if(scanned==MP_DIR_SCAN_MAX)dir_truncated=true;
    if(f_closedir(&dir)!=FR_OK)dir_error=2;
    if(dir_error)entry_count=0;
}
void mp_directory_reply(unsigned n,uint8_t r[40]){
    memset(r,0,40);memcpy(r,"DIR!",4);
    r[4]=(uint8_t)dir_error;r[5]=(uint8_t)entry_count;
    r[6]=(uint8_t)n;r[7]=dir_truncated?1:0;
    if(dir_error||!n)return;
    if(n>entry_count){r[4]=3;return;}
    memcpy(r+8,entries[n-1].label,strlen(entries[n-1].label));
}
void mp_load(void){
    if(mp_state()!=MP_LOADING)return;
    FIL f;UINT got=0;
    if(f_open(&f,selected_path,FA_READ)!=FR_OK){fail(MP_E_FILE);return;}
    FSIZE_t n=f_size(&f);
    if(!n||n>sizeof song){f_close(&f);fail(MP_E_SIZE);return;}
    FRESULT rc=f_read(&f,song,(UINT)n,&got);
    FRESULT close_rc=f_close(&f);
    if(rc!=FR_OK||close_rc!=FR_OK||got!=n){fail(MP_E_FILE);return;}
    size=got;
    if(smf_run(song,size,NULL,NULL,NULL)){fail(MP_E_SMF);return;}
    set(MP_LOADED);
}
bool mp_start(void){
    if(mp_state()!=MP_LOADED)return false;
#ifdef ATARI_TRACKER
    tracker_reset(&telemetry);
#endif
    atomic_store(&stop,false);set(MP_PLAYING);return true;
}
void mp_stop(void){if(mp_state()==MP_PLAYING)atomic_store(&stop,true);}
void mp_abort(void){if(mp_state()==MP_PLAYING)fail(MP_E_USB);}
typedef struct {uint64_t due;} Clock;
static bool wait_us(uint64_t us,void *v){
    Clock *c=v;c->due+=us;
    while(time_us_64()<c->due){
        if(atomic_load(&stop)||hcd_port_speed()!=HCD_SPEED_FULL)return false;
        uint64_t now=time_us_64();if(now>=c->due)break;
        uint64_t left=c->due-now;sleep_us(left>2000?2000:(uint32_t)left);
    }
    return !atomic_load(&stop)&&hcd_port_speed()==HCD_SPEED_FULL;
}
static bool send(uint8_t s,uint8_t a,uint8_t b,void *ctx){
    (void)ctx;
    bool ok=otg_send(s>>4,s,a,b,false);
#ifdef ATARI_TRACKER
    if(ok)tracker_note(&telemetry,s,a,b);
#endif
    return ok;
}
static bool panic_all(void){
    bool ok=true;
    for(unsigned ch=0;ch<16;ch++){
        if(hcd_port_speed()!=HCD_SPEED_FULL)return false;
        if(!otg_send(0xb,0xb0|ch,64,0,false))return false;
        if(!otg_send(0xb,0xb0|ch,123,0,false))return false;
        if(!otg_send(0xb,0xb0|ch,120,0,false))return false;
    }
    return ok;
}
bool mp_play(void){
    Clock clock={time_us_64()};
    int rc=smf_run(song,size,wait_us,send,&clock);
    bool stopped=atomic_load(&stop);
    bool ok=panic_all();
    if(!ok||rc==3||(rc==2&&!stopped)){fail(MP_E_USB);return false;}
    if(rc==1){fail(MP_E_SMF);return false;}
    set(stopped?MP_STOPPED:MP_DONE);return true;
}
void mp_reply(uint8_t r[8]){
    memcpy(r,"PLAY",4);r[4]=(uint8_t)mp_state();r[5]=(uint8_t)atomic_load(&err);r[6]=(uint8_t)slot;r[7]=0;
}

#ifdef ATARI_TRACKER
void mp_tracker_reply(uint8_t r[56]){
    memcpy(r,"TRK!",4);r[4]=(uint8_t)mp_state();r[5]=(uint8_t)atomic_load(&err);
    r[6]=(uint8_t)slot;r[7]=0;tracker_snapshot(&telemetry,r+8);
}
void mp_peak_reply(uint8_t r[56]){
    memcpy(r,"TRK!",4);r[4]=(uint8_t)mp_state();r[5]=(uint8_t)atomic_load(&err);
    r[6]=(uint8_t)slot;r[7]=0;tracker_peaks(&telemetry,r+8);
}
#endif
