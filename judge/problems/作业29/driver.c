#include <stdio.h>

int aggregate(const int *a, int n, int (*op)(int, int));

static int op_add(int x, int y) {
    return x + y;
}

static int op_max(int x, int y) {
    return x > y ? x : y;
}

static int op_min(int x, int y) {
    return x < y ? x : y;
}

static int op_xor(int x, int y) {
    return x ^ y;
}

static int op_abs_diff(int x, int y) {
    return x >= y ? x - y : y - x;
}

int main(void) {
    int mode, n;
    int a[1005];
    if (scanf("%d %d", &mode, &n) != 2) {
        return 1;
    }
    for (int i = 0; i < n; i++) {
        if (scanf("%d", &a[i]) != 1) {
            return 1;
        }
    }
    int (*ops[])(int, int) = {op_add, op_max, op_min, op_xor, op_abs_diff};
    if (mode < 1 || mode > 5) {
        return 1;
    }
    printf("%d\n", aggregate(a, n, ops[mode - 1]));
    return 0;
}
