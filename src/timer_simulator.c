#include <stdio.h>

int timer_counter = 0;

void timer_start(int limit) {
    printf("Timer Started\n");

    for (timer_counter = 1; timer_counter <= limit; timer_counter++) {
        printf("Timer Count: %d\n", timer_counter);
    }

    printf("Timer Completed\n");
}

int main() {
    printf("Timer Simulation Started\n");

    timer_start(5);

    printf("Timer Simulation Finished\n");

    return 0;
}
