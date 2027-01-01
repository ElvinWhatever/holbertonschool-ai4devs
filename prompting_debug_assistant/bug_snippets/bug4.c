#include <stdio.h>

int find_max(int arr[], int size) {
    int max = arr[0];
    for (int i = 1; i <= size; i++) {
        if (arr[i] > max) {
            max = arr[i];
        }
    }
    return max;
}

int main(void) {
    int numbers[] = {12, 45, 7, 89, 23};
    int size = 5;
    printf("Max value: %d\n", find_max(numbers, size));
    return 0;
}
