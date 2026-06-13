// clean_input.c
#include <stdio.h>
#include <string.h>
#include <ctype.h>

// This program receives the user message as a single command-line argument
// and prints a cleaned lowercase version with only alphanumeric and spaces.

int main(int argc, char* argv[]) {
    if (argc < 2) return 0;

    // Join all args from 1..argc-1 into a single string (preserve spaces)
    int total = 0;
    for (int i = 1; i < argc; ++i) total += strlen(argv[i]) + 1;
    char input[2000];
    int pos = 0;
    for (int i = 1; i < argc; ++i) {
        if (i > 1) input[pos++] = ' ';
        strcpy(input + pos, argv[i]);
        pos += strlen(argv[i]);
    }
    input[pos] = '\0';

    char cleaned[2000];
    int j = 0;
    for (int i = 0; i < (int)strlen(input); ++i) {
        unsigned char ch = input[i];
        if (isalnum(ch) || ch == ' ') {
            cleaned[j++] = tolower(ch);
        }
        // ignore other characters
    }
    cleaned[j] = '\0';
    printf("%s", cleaned);
    return 0;
}
