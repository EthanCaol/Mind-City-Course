#include <stdio.h>

void find_minmax(const int *a, int n, int *min_val, int *max_val);

static int a[100005];

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) {
        return 1;
    }
    for (int i = 0; i < n; i++) {
        if (scanf("%d", &a[i]) != 1) {
            return 1;
        }
    }
    int min_val = 0, max_val = 0;
    find_minmax(a, n, &min_val, &max_val);
    printf("%d %d\n", min_val, max_val);
    return 0;
}
