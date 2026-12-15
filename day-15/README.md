# Day 15：字母异位词判断（anagram check）

## 做法

两个字符串如果是字母异位词，就是字符种类和个数完全相同、只是顺序不同。先忽略大小写和非字母数字字符，再统计字符个数比对。

- `_clean(text)`：转小写，只留字母和数字。
- `is_anagram(first, second)`：长度不同直接返回假；先数第一个字符串每个字符出现几次，再用第二个字符串逐个扣减，扣不下去或最后有剩余就是假。
- `group_anagrams(words)`：把每个词的字符排序后当作键，键相同的词就是一组异位词。

`"listen"` 和 `"silent"` 是异位词，`"Dormitory"` 和 `"dirty room"` 也是，`"hello"` 和 `"world"` 不是。

## 运行方法

```bash
python3 day-15/anagram.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
