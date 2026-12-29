from pathlib import Path

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("煎饼食谱：面粉、鸡蛋、牛奶调成面糊，小火煎至两面金黄即可。\n", encoding="utf-8")



