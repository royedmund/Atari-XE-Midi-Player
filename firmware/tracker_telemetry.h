#ifndef TRACKER_TELEMETRY_H
#define TRACKER_TELEMETRY_H
#include <stdint.h>
#include <stdatomic.h>
/* Each channel publishes one coherent last successfully transmitted Note On.
 * Single writer (USB core); clear only before handing a new song to USB core.
 * The monitor samples events; this is NOT polyphonic state or an event log.
 */
typedef struct { atomic_uint channel[16]; } tracker_telemetry;
static inline void tracker_reset(tracker_telemetry *t){
    for(unsigned i=0;i<16;i++)atomic_store_explicit(&t->channel[i],0,memory_order_relaxed);
}
static inline void tracker_note(tracker_telemetry *t,uint8_t status,uint8_t note,uint8_t velocity){
    if((status&0xf0)!=0x90||!velocity||note>127||velocity>127)return;
    atomic_uint *p=&t->channel[status&15];
    unsigned seq=(atomic_load_explicit(p,memory_order_relaxed)>>16)&255;
    seq=seq==255?1:seq+1;
    atomic_store_explicit(p,(seq<<16)|((unsigned)velocity<<8)|note,memory_order_release);
}
static inline void tracker_snapshot(const tracker_telemetry *t,uint8_t r[48]){
    for(unsigned i=0;i<16;i++){
        unsigned v=atomic_load_explicit(&t->channel[i],memory_order_acquire);
        r[i*3]=(uint8_t)v;r[i*3+1]=(uint8_t)(v>>8);r[i*3+2]=(uint8_t)(v>>16);
    }
}
#endif
