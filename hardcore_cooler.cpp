#include <windows.h>
#include <powrprof.h>
#include <iostream>
#include <thread>
#include <chrono>

#pragma comment(lib, "PowrProf.lib")

// This is the GUID for the "Power Saver" plan (Deep Cooling)
const GUID POWER_SAVER = { 0xa1841308, 0x3541, 0x4fab, { 0xbc, 0x81, 0xf7, 0x15, 0x56, 0xf2, 0x0b, 0x4a } };
// This is the GUID for "High Performance" (Fasten)
const GUID HIGH_PERF   = { 0x8c5e7fda, 0xe8bf, 0x4a96, { 0x9a, 0x85, 0xa6, 0xe2, 0x3a, 0x8c, 0x63, 0x5c } };

void PenetrateHardware(bool coolDown) {
    if (coolDown) {
        std::cout << "[!] DEEP PENETRATION: Forcing Power Saver..." << std::endl;
        PowerSetActiveScheme(NULL, &POWER_SAVER);
    } else {
        std::cout << "[*] BOOST: Returning to High Performance..." << std::endl;
        PowerSetActiveScheme(NULL, &HIGH_PERF);
    }
}

int main() {
    std::cout << "--- HARDWARE PENETRATION COOLER ACTIVE ---" << std::endl;

    while (true) {
        // In C++, we can get extremely accurate system states
        SYSTEM_INFO sysInfo;
        GetSystemInfo(&sysInfo);

        MEMORYSTATUSEX memInfo;
        memInfo.dwLength = sizeof(MEMORYSTATUSEX);
        GlobalMemoryStatusEx(&memInfo);

        // Logic: If memory load is too high, it usually means the CPU is cooking
        if (memInfo.dwMemoryLoad > 1) {
            PenetrateHardware(true);
        } else if (memInfo.dwMemoryLoad < 30) {
            PenetrateHardware(false);
        }

        std::this_thread::sleep_for(std::chrono::seconds(5));
    }
    return 0;
}