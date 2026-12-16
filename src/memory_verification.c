#include <stdio.h>
#include <stdint.h>

#define MEMORY_SIZE 16

uint32_t memory[MEMORY_SIZE];

int write_memory(int address, uint32_t value) {

    if (address < 0 || address >= MEMORY_SIZE) {
        printf("Memory Write Error: Invalid Address\n");
        return 0;
    }

    memory[address] = value;
    return 1;
}

int read_memory(int address, uint32_t *value) {

    if (address < 0 || address >= MEMORY_SIZE) {
        printf("Memory Read Error: Invalid Address\n");
        return 0;
    }

    *value = memory[address];
    return 1;
}

int main() {

    uint32_t value;

    printf("Memory Verification Started\n");

    write_memory(0, 100);
    write_memory(5, 500);
    write_memory(15, 1500);

    read_memory(0, &value);
    printf("Memory[0] = %u\n", value);

    read_memory(5, &value);
    printf("Memory[5] = %u\n", value);

    read_memory(15, &value);
    printf("Memory[15] = %u\n", value);

    printf("Memory Verification Completed\n");

    return 0;
}
