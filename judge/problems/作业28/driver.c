#include <stdio.h>
#include <string.h>

const char *my_strstr(const char *s, const char *t);

static void strip_eol(char *buf) {
    size_t len = strlen(buf);
    while (len > 0 && (buf[len - 1] == '\n' || buf[len - 1] == '\r')) {
        buf[--len] = '\0';
    }
}

int main(void) {
    char s[1005] = "";
    char t[1005] = "";
    if (!fgets(s, sizeof(s), stdin)) {
        return 1;
    }
    if (!fgets(t, sizeof(t), stdin)) {
        t[0] = '\0';
    }
    strip_eol(s);
    strip_eol(t);

    const char *pos = my_strstr(s, t);
    if (pos == NULL) {
        printf("-1\n");
    } else {
        printf("%lld\n", (long long)(pos - s));
    }
    return 0;
}
