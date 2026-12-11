#include <stdio.h>

void merge_arrays(const int *a, int n, const int *b, int m, int *c);

static int a[50005];
static int b[50005];
static int c[100005];

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) {
        return 1;
    }
    for (int i = 0; i < n; i++) {
        if (scanf("%d", &a[i]) != 1) {
            return 1;
        }
    }
    for (int i = 0; i < m; i++) {
        if (scanf("%d", &b[i]) != 1) {
            return 1;
        }
    }
    merge_arrays(a, n, b, m, c);
    for (int i = 0; i < n + m; i++) {
        printf("%d%c", c[i], i + 1 == n + m ? '\n' : ' ');
    }
    return 0;
}
