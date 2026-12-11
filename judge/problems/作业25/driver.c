#include <stdio.h>

int remove_element(int *a, int n, int val);

static int a[100005];

int main(void) {
    int n, val;
    if (scanf("%d %d", &n, &val) != 2) {
        return 1;
    }
    for (int i = 0; i < n; i++) {
        if (scanf("%d", &a[i]) != 1) {
            return 1;
        }
    }
    int k = remove_element(a, n, val);
    printf("%d\n", k);
    for (int i = 0; i < k; i++) {
        printf("%d%c", a[i], i + 1 == k ? '\n' : ' ');
    }
    return 0;
}
