/* Core 0 owns FatFs and loads the immutable song buffer; core 1 owns USB. */
#include "sd_player.h"
#include "smf_player.h"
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
static atomic_uint state=ATOMIC_VAR_INIT(MP_IDLE),err=ATOMIC_VAR_INIT(0);
static atomic_bool stop=ATOMIC_VAR_INIT(false);
unsigned mp_state(void){return atomic_load_explicit(&state,memory_order_acquire);}
static void set(unsigned s){atomic_store_explicit(&state,s,memory_order_release);}
static void fail(unsigned e){atomic_store(&err,e);set(MP_ERROR);}
void mp_select(unsigned n){
    if(n<1||n>9||mp_state()==MP_PLAYING||mp_state()==MP_LOADING)return;
    slot=n;size=0;atomic_store(&err,0);set(MP_LOADING);
}
void mp_load(void){
    if(mp_state()!=MP_LOADING)return;
    char path[]="0:/MIDI/SONG1.MID";
    path[12]=(char)('0'+slot);
    FIL f;UINT got=0;
    if(f_open(&f,path,FA_READ)!=FR_OK){fail(MP_E_FILE);return;}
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
    return otg_send(s>>4,s,a,b,false);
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
