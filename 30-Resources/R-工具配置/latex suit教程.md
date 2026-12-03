
# 重要快捷键
![[Pasted image 20260721203455.png]]
# 数学字母
以上大多数字母可以通过`latex suit`插件进行快速简写，基本逻辑为

- `@ <首字母>`可以自动转化为相应的希腊字母
- 直接拼出这个希腊字母，插件会在前面加上`\`
- 下面给出各字母对应的命令及简写(==简写空白则表示该字母最方便的表示为`@ <首字母>`的形式==)
- 注意: 其中:p表示\varphi以及Pi表示\Pi是我自定义的命令
![[Pasted image 20260721203954.png]]
# 数学物理符号
![[Pasted image 20260721204102.png]]

# Latex 表达式：
\frac{1}{x}  代表分数的分数线 $\frac{a}{b}$  
# 快捷键替换
## Snippet

插件实现替代的原理是使用[Snippets](https://zhida.zhihu.com/search?content_id=266118906&content_type=Article&match_order=1&q=Snippets&zhida_source=entity)(代码片段)来进行的, 所以我们可以自己编写代码片段来定制快捷键, 但是可能会出现冲突的情况, 因此最好在自己写的代码后加注释, 方便日后DeBug.

### 语法

```text
{trigger:"关键词", replacement:"替换词", option:""},
```

替换词前需要加转义符, 比如想要输出`\la`, 就需要给`replacement`一个`\\la`的指令. `option`选项决定在何时触发, 下面是一个详细表格.

| 标志  | 含义                                                                                                                                                          |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| m   | 仅在 [math mode](https://zhida.zhihu.com/search?content_id=266118906&content_type=Article&match_order=1&q=math+mode&zhida_source=entity) 中触发（数学环境）            |
| t   | 仅在 [text mode](https://zhida.zhihu.com/search?content_id=266118906&content_type=Article&match_order=1&q=text+mode&zhida_source=entity) 中触发（普通文本）            |
| A   | 不需要转义符Tab也可被识别为trigger                                                                                                                                      |
| r   | 允许使用正则表达式作为 trigger                                                                                                                                         |
| n   | 不自动添加空格（no space）                                                                                                                                           |
| s   | 在触发后自动添加一个空格                                                                                                                                                |
| w   | 仅在单词边界（word boundary）触发                                                                                                                                     |
| i   | 匹配时忽略大小写（[case-insensitive](https://zhida.zhihu.com/search?content_id=266118906&content_type=Article&match_order=1&q=case-insensitive&zhida_source=entity)） |
| e   | 允许 snippet 替换选中文本（即选中一段内容后直接包裹）                                                                                                                             |
# 空格

| `\quad`  | 一个四空格  | 约 1 em（当前字体大小） |
| -------- | ------ | -------------- |
| `\qquad` | 两个四空格  | 约 2 em         |
| ~        | 不可断行空格 | 1em            |
# 大括号
![[Pasted image 20260803180659.png]]
# 其他符号
$\Delta x$
$\xi$