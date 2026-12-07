#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void setup(void) {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    setbuf(stderr, NULL);
}

void win(void) {
    FILE *fp = fopen("flag.txt", "r");
    char flag[128];

    if (!fp) {
        puts("flag.txt not found");
        exit(1);
    }

    if (fgets(flag, sizeof(flag), fp) == NULL) {
        puts("failed to read flag");
        fclose(fp);
        exit(1);
    }

    printf("Congratulations! %s\n", flag);
    fclose(fp);
    exit(0);
}

void vuln(void) {
    char name[64];
    char buf[64];

    puts("What's your name?");
    read(0, name, 64);

    puts("Hello!");
    printf(name);
    puts("");

    puts("Tell me something:");
    read(0, buf, 256);

    puts("Bye!");
}

int main(void) {
    setup();
    vuln();
    return 0;
}
