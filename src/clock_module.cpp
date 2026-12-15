// IcebornClock: formats the Windows local time for Iceborn Suite Core.
// No game memory, no hooks; Core calls sample() from its worker thread.
#include <windows.h>
#include <cstdio>
#include "../dependencies/core/clock-dev.1/iceborn_clock.h"

namespace {
uint32_t sample(uint32_t flags,char* text,uint32_t capacity) {
    if(!text || !capacity)return 0;
    SYSTEMTIME now{};
    GetLocalTime(&now);
    int length;
    if(flags&ICEBORN_CLOCK_24H) {
        length=_snprintf_s(text,capacity,_TRUNCATE,"%02u:%02u",unsigned(now.wHour),unsigned(now.wMinute));
    } else {
        const unsigned hour=now.wHour%12?now.wHour%12:12;
        length=_snprintf_s(text,capacity,_TRUNCATE,"%u:%02u %s",hour,unsigned(now.wMinute),now.wHour<12?"AM":"PM");
    }
    if(length<=0) {text[0]=0;return 0;}
    return static_cast<uint32_t>(length);
}
constexpr IcebornClockModule module{sizeof(IcebornClockModule),ICEBORN_CLOCK_ABI,ICEBORN_CLOCK_PERIOD_MS,sample};
}

extern "C" __declspec(dllexport) const IcebornClockModule* IcebornQueryClockModule(uint32_t abi) {
    return abi==ICEBORN_CLOCK_ABI?&module:nullptr;
}
