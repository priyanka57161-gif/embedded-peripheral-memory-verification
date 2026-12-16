#include <stdio.h>

#define GPIO_PIN_COUNT 8

int gpio_pins[GPIO_PIN_COUNT];

void gpio_set_pin(int pin, int value) {

    if (pin < 0 || pin >= GPIO_PIN_COUNT) {
        printf("Invalid GPIO Pin\n");
        return;
    }

    gpio_pins[pin] = value;
    printf("GPIO Pin %d Set to %d\n", pin, value);
}

int gpio_read_pin(int pin) {

    if (pin < 0 || pin >= GPIO_PIN_COUNT) {
        printf("Invalid GPIO Pin\n");
        return -1;
    }

    return gpio_pins[pin];
}

int main() {

    printf("GPIO Simulation Started\n");

    gpio_set_pin(0, 1);
    gpio_set_pin(3, 0);
    gpio_set_pin(7, 1);

    printf("GPIO Pin 0 Read: %d\n", gpio_read_pin(0));
    printf("GPIO Pin 3 Read: %d\n", gpio_read_pin(3));
    printf("GPIO Pin 7 Read: %d\n", gpio_read_pin(7));

    printf("GPIO Simulation Completed\n");

    return 0;
}
