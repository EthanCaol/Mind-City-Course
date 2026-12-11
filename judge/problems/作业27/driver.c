#include <stdio.h>

void del_char(char *s, char c);

int main(void) {
    char s[1005];
    char c;
    if (scanf("%1004s %c", s, &c) != 2) {
        return 1;
    }
    del_char(s, c);
    printf("%s\n", s);
    return 0;
}
