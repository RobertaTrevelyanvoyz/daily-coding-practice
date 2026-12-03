# Day 2：回文判断（palindrome check）

## 做法

`is_palindrome(text)` 先把字符串统一小写，并去掉所有非字母数字字符，
再把清理后的字符串与它的反转比较：相等就是回文。

- `"A man, a plan, a canal: Panama"` → 清理后是 `amanaplanacanalpanama`，是回文
- `"hello"` → 清理后仍是 `hello`，反转不同，不是回文

## 运行方法

```bash
python3 day-02/palindrome.py
```

先跑少量 `assert` 自测，通过后打印几个示例的判断结果。
