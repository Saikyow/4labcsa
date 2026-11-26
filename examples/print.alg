// Вывод числа в десятичном виде.

fn print(n) {
    let digits[11];
    let count = 0;
    let negative = n < 0;
    // Работаем с отрицательным числом: -2147483648 нельзя сделать положительным.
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

fn main() {
    print(10);
    out(1, '\n');
    print(-2147483648);
}
