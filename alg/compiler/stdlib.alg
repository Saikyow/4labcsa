fn print(n) {
    let digits[10];
    let count = 0;
    let negative = n < 0;

    if (!negative) {
        n = -n;
    }

    while (count == 0 || n != 0) {
        digits[count] = '0' - n % 10;
        n = n / 10;
        count = count + 1;
    }

    if (negative) {
        out(1, '-');
    }

    while (count > 0) {
        count = count - 1;
        out(1, digits[count]);
    }
}
fn print_str(s) {
    let i = 1;
    while (i <= s[0]) {
        out(1, s[i]);
        i = i + 1;
    }
}