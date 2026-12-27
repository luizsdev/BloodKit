#include "lineindex.h"
#include <stdio.h>

int main(void) {
    const uint8_t text[] = "first\r\nsecond\n";
    uint64_t offsets[sizeof text];
    if (blood_thread_enter() != 0) return 1;
    uint64_t result = bk_lineindex(text, sizeof text - 1, offsets, sizeof text);
    blood_thread_leave();
    if (result != 4 || offsets[0] != 0 || offsets[1] != 7 || offsets[2] != 14) return 2;
    puts("LineIndex C example passed");
    return 0;
}
