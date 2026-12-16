#include <stdio.h>

char uart_buffer[100];

void uart_send(char message[]) {
    int i = 0;

    while (message[i] != '\0' && i < 99) {
        uart_buffer[i] = message[i];
        i++;
    }

    uart_buffer[i] = '\0';
    printf("UART Sent: %s\n", uart_buffer);
}

void uart_receive() {
    printf("UART Received: %s\n", uart_buffer);
}

int main() {
    printf("UART Simulation Started\n");

    uart_send("Hello Embedded System");
    uart_receive();

    printf("UART Simulation Completed\n");

    return 0;
}
