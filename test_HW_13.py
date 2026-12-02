from unittest_print import print_results, print_test
from functions_HW_13 import cipher_shift, decipher_shift


print_test(
    "cipher_shift: small positive shift (1) with upper wrap-around",
    "ifmmp ",
    cipher_shift("hello~", 1),
)
print_test(
    "decipher_shift: small positive shift (1) with lower wrap-around",
    "hello~",
    decipher_shift("ifmmp ", 1),
)


print_test(
    "cipher_shift: small negative shift (-1) with lower wrap-around",
    "~gdkkn",
    cipher_shift(" hello", -1),
)
print_test(
    "decipher_shift: small negative shift (-1) with upper wrap-around",
    " hello",
    decipher_shift("~gdkkn", -1),
)


sample_text = "Hello, World! ~123"
shifted_1000 = cipher_shift(sample_text, 1000)
print_test(
    "cipher_shift: big positive shift (1000) equals shift (50)",
    cipher_shift(sample_text, 50),
    shifted_1000,
)
print_test(
    "decipher_shift: big positive shift (1000) restores original text",
    sample_text,
    decipher_shift(shifted_1000, 1000),
)


shifted_neg_1000 = cipher_shift(sample_text, -1000)
print_test(
    "cipher_shift: big negative shift (-1000) equals shift (-50)",
    cipher_shift(sample_text, -50),
    shifted_neg_1000,
)
print_test(
    "decipher_shift: big negative shift (-1000) restores original text",
    sample_text,
    decipher_shift(shifted_neg_1000, -1000),
)


print_test(
    "cipher_shift: zero shift leaves text unchanged",
    sample_text,
    cipher_shift(sample_text, 0),
)
print_test(
    "decipher_shift: full cycle shift (95) leaves text unchanged",
    sample_text,
    decipher_shift(sample_text, 95),
)

print_results()