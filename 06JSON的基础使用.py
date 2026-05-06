import json
d = {
    "name": "王",
    "age": 42
}  # 字典

s = json.dumps(d, ensure_ascii=False)   # 转换为json字符串

print(s)  # 标准JSON双引号
print(d)


k = [
{
    "name": "王",
    "age": 42
},
    {
    "name": "李",
    "age": 45
},
{
    "name": "刘",
    "age": 40
}
]

l = json.dumps(k, ensure_ascii=False)
print(l)

json_str = '{"name": "王", "age": 42}'
json_str_array = '[{"name": "王", "age": 42}, {"name": "李", "age": 45}, {"name": "刘", "age": 40}]'


m = json.loads(json_str)
n = json.loads(json_str_array)

print(m, type(m))
print(n, type(n))