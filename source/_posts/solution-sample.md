---
title: （示例）题解：A + B Problem
date: 2026-04-12 20:00:00
categories: 题解
tags: [入门, 模拟]
---

这是一篇示例题解，用来展示代码高亮和公式的效果。

<!-- more -->

## 题意

给定两个整数 $a$ 和 $b$，输出 $a + b$。数据范围 $|a|, |b| \le 10^{18}$。

## 思路

答案可能超过 `int` 的范围，用 `long long` 存储。时间复杂度 $O(1)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    long long a, b;
    cin >> a >> b;
    cout << a + b << '\n';
    return 0;
}
```
