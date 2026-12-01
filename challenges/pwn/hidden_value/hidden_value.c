// Local practice pwn challenge. Build: gcc -w -fno-stack-protector -O0 -o hidden_value hidden_value.c
// Run in this directory so it can read flag.txt:  ./hidden_value
#include <stdio.h>
#include <unistd.h>

int main(void) {
    struct { char buf[44]; unsigned int check; } s = {{0}, 0};
    setvbuf(stdout, NULL, _IONBF, 0);
    printf("What is the hidden value? ");
    read(0, s.buf, sizeof(s));          /* reads up to 48 bytes into a 44-byte buffer */
    if (s.check == 0xdeadbeef) {
        FILE *f = fopen("flag.txt", "r");
        char line[128];
        if (f && fgets(line, sizeof line, f)) printf("%s", line);
    } else {
        printf("Wrong. check = 0x%08x\n", s.check);
    }
    return 0;
}
