# Day 7：词频统计（word frequency）

## 做法

`count_words(text)` 先把文本转小写，用正则 `[a-z0-9]+` 抠出单词（标点直接丢掉），
再用字典数每个单词出现几次；空文本返回空字典。

`top_words(text, n)` 在词频字典上排序：次数从高到低，次数相同按单词字母顺序，
取前 `n` 个。这样排序结果稳定，每次跑都一样。

- `"hello world hello"` → `{"hello": 2, "world": 1}`
- `"Hello, hello! HELLO?"` → `{"hello": 3}`（大小写、标点都不影响计数）
- `"b a b a c"` 的前 2 个高频词 → `[("a", 2), ("b", 2)]`（并列时按字母顺序）

## 运行方法

```bash
python3 day-07/word_frequency.py
```

先跑少量 `assert` 自测，通过后打印一段示例文本的词频和前 3 个高频词。
