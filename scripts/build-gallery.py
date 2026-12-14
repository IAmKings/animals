#!/usr/bin/env python3
"""生成 icons/ 的浏览页 index.html（GitHub Pages 入口）。

页面用 <img> 引用真实文件，不内联 SVG 内容，所以打开时看到的就是
icons/ 里的文件本身，不会和磁盘上的素材不同步。

用法：
    python3 scripts/build-gallery.py
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = os.path.join(ROOT, "icons")
INDEX = os.path.join(ICONS, "index.json")
OUTPUT = os.path.join(ROOT, "index.html")

# 目录名 → 中文名。新增动物时必须在这里补一条，否则生成脚本会报错，
# 避免出现「图标有了但搜不到中文名」的情况。
ZH_NAMES = {
    "african-golden-wolf": "非洲金狼",
    "african-penguin": "非洲企鹅",
    "african-spiny-mouse": "非洲刺鼠",
    "african-wild-dog": "非洲野犬",
    "albatross": "信天翁",
    "alligator-gar": "鳄雀鳝",
    "alpaca": "羊驼",
    "andean-toad": "安第斯蟾",
    "angelfish": "神仙鱼",
    "anglerfish": "鮟鱇",
    "angora-rabbit": "安哥拉兔",
    "ankylosaurus": "甲龙",
    "anomalocaris": "奇虾",
    "ant": "蚂蚁",
    "ant-leaf": "切叶蚁",
    "ant-spider": "蚁蛛",
    "antelope": "羚羊",
    "ape": "猿",
    "aphid": "蚜虫",
    "archaeopteryx": "始祖鸟",
    "archerfish": "射水鱼",
    "armadillo": "犰狳",
    "armored-fish": "甲胄鱼",
    "arowana": "龙鱼",
    "asian-openbill": "钳嘴鹳",
    "atlantic-wolffish": "大西洋狼鱼",
    "atlas-moth": "皇蛾",
    "axolotl": "墨西哥钝口螈",
    "babirusa": "鹿豚",
    "baboon": "狒狒",
    "bactrian-camel": "双峰驼",
    "badger": "獾",
    "baiji": "白鱀豚",
    "bar-headed-goose": "斑头雁",
    "bark-spider": "树皮蛛",
    "barnacle": "藤壶",
    "barrel-jellyfish": "桶水母",
    "basilosaurus": "龙王鲸",
    "basking-shark": "姥鲨",
    "bat": "蝙蝠",
    "bear": "熊",
    "beaver": "河狸",
    "bedbug": "臭虫",
    "bee": "蜜蜂",
    "bee-eater": "蜂虎",
    "beelzebufo": "魔鬼蛙",
    "beetle": "甲虫",
    "beluga": "白鲸",
    "betta": "斗鱼",
    "bichir": "多鳍鱼",
    "bighead-carp": "鳙鱼",
    "bird": "鸟",
    "bird-of-paradise": "极乐鸟",
    "bisuo-bird": "蔽索鸟",
    "black-snub-nosed-monkey": "滇金丝猴",
    "black-soldier-fly": "黑水虻",
    "black-stork": "黑鹳",
    "black-widow": "黑寡妇蛛",
    "blind-snake": "盲蛇",
    "blobfish": "水滴鱼",
    "blue-jay": "冠蓝鸦",
    "bobtail-cat": "短尾猫",
    "bornean-rhinoceros": "婆罗洲犀",
    "bowhead-whale": "弓头鲸",
    "brazilian-murex": "巴西骨螺",
    "brazilian-wandering-spider": "巴西游走蛛",
    "brontosaurus": "雷龙",
    "bumblebee": "熊蜂",
    "bumpy-toad": "疣蟾",
    "burying-beetle": "葬甲",
    "butterfly": "蝴蝶",
    "c-elegans": "秀丽隐杆线虫",
    "caddisfly": "石蛾",
    "caecilian": "蚓螈",
    "california-condor": "加州神鹫",
    "camel": "骆驼",
    "camel-cricket": "骆驼蟋蟀",
    "canada-goose": "加拿大雁",
    "capuchin": "卷尾猴",
    "carp": "鲤鱼",
    "carpenter-ant": "木匠蚁",
    "carrion-beetle": "尸甲",
    "cat": "猫",
    "caterpillar": "毛毛虫",
    "catfish": "鲶鱼",
    "cave-lion": "洞狮",
    "centipede": "蜈蚣",
    "cheetah": "猎豹",
    "chicken": "鸡",
    "chihuahua": "吉娃娃",
    "chilean-recluse": "智利隐蛛",
    "chinchilla": "毛丝鼠",
    "chinese-crested-tern": "中华凤头燕鸥",
    "chinese-pond-turtle": "中华草龟",
    "chinese-softshell-turtle": "中华鳖",
    "chinese-sturgeon": "中华鲟",
    "chiton": "石鳖",
    "cicada": "蝉",
    "cichlid": "慈鲷",
    "civet": "灵猫",
    "clam": "蛤蜊",
    "climbing-perch": "攀鲈",
    "clouded-leopard": "云豹",
    "clouded-pike-cichlid": "云斑狗鱼鲷",
    "clownfish": "小丑鱼",
    "cobra": "眼镜蛇",
    "cockatoo": "凤头鹦鹉",
    "cockroach": "蟑螂",
    "cod": "鳕鱼",
    "coelacanth": "腔棘鱼",
    "coffee-berry-borer": "咖啡果小蠹",
    "color-changing-frog": "变色蛙",
    "colorado-river-toad": "科罗拉多河蟾",
    "colugo": "鼯猴",
    "comb-jelly": "栉水母",
    "conch-snail": "凤螺",
    "coral-reef": "珊瑚礁",
    "cordyceps": "冬虫夏草",
    "cow": "牛",
    "coyote": "郊狼",
    "coypu": "海狸鼠",
    "crab": "螃蟹",
    "crab-spider": "蟹蛛",
    "crag-martin": "崖沙燕",
    "crayfish": "小龙虾",
    "crested-curved-bill-bird": "冠弯嘴鸟",
    "crested-ibis": "朱鹮",
    "cricket": "蟋蟀",
    "crocodile": "鳄鱼",
    "crocodile-mascot": "卡通鳄",
    "crow": "乌鸦",
    "crown-of-thorns-starfish": "棘冠海星",
    "cuckoo": "杜鹃",
    "dairy-cow": "奶牛",
    "dalmatian-pelican": "斑嘴鹈鹕",
    "daphnia": "水蚤",
    "darkling-beetle": "拟步甲",
    "dead-leaf-butterfly": "枯叶蝶",
    "deaths-head-hawkmoth": "骷髅天蛾",
    "deep-sea-barnacle": "深海藤壶",
    "deep-sea-isopod": "深海具足虫",
    "deer": "鹿",
    "desert-rain-frog": "沙漠雨蛙",
    "desert-spider": "沙漠蛛",
    "desert-tortoise": "沙漠陆龟",
    "dhole": "豺",
    "dinofelis": "恐猫",
    "dinosaur": "恐龙",
    "dodo": "渡渡鸟",
    "dog": "狗",
    "dollarbird": "三宝鸟",
    "dolphin": "海豚",
    "dong-tao-rooster": "东涛鸡",
    "donkey": "驴",
    "dragon": "龙",
    "dragonfly": "蜻蜓",
    "duck": "鸭子",
    "dust-mite": "尘螨",
    "eagle": "鹰",
    "earthworm": "蚯蚓",
    "eel": "鳗鱼",
    "egret": "白鹭",
    "electric-eel": "电鳗",
    "elephant": "大象",
    "elephant-seal": "象海豹",
    "elephant-shrew": "象鼩",
    "emperor-penguin": "帝企鹅",
    "eurypterid": "板足鲎",
    "fairywren": "细尾鹩莺",
    "falcon": "猎鹰",
    "fallow-deer": "黇鹿",
    "feathered-dinosaur": "羽龙",
    "ferret": "雪貂",
    "fiddler-crab": "招潮蟹",
    "field-civet": "田野灵猫",
    "finless-porpoise": "江豚",
    "firefly": "萤火虫",
    "fish": "鱼",
    "fish-mascot": "卡通鱼",
    "fishing-cat": "渔猫",
    "fishing-spider": "捕鱼蛛",
    "flame-bird": "火焰鸟",
    "flamingo": "火烈鸟",
    "flatworm": "扁虫",
    "flea": "跳蚤",
    "flower-crab-spider": "花蟹蛛",
    "flowerhorn": "罗汉鱼",
    "fly": "苍蝇",
    "fly-catching-ant": "捕蝇蚁",
    "flying-cat": "飞猫",
    "flying-fish": "飞鱼",
    "fork-tailed-drongo": "叉尾卷尾",
    "fox": "狐狸",
    "frilled-shark": "皱鳃鲨",
    "frog": "青蛙",
    "fruit-fly": "果蝇",
    "fulmar": "暴风鹱",
    "funnel-web-spider": "漏斗网蛛",
    "galapagos-centipede": "加拉帕戈斯蜈蚣",
    "galapagos-tortoise": "加拉帕戈斯象龟",
    "gambian-pouched-rat": "非洲巨鼠",
    "gecko": "壁虎",
    "giant-bird": "巨鸟",
    "giant-cheeked-reptile": "巨颊龙",
    "giant-clam": "大砗磲",
    "giant-dobsonfly": "巨齿蛉",
    "giant-jaw-ant": "巨颚蚁",
    "giant-python": "网纹蟒",
    "giant-salamander": "大鲵",
    "giant-snail": "大蜗牛",
    "giant-water-bug": "田鳖",
    "gibbon": "长臂猿",
    "giraffe": "长颈鹿",
    "glass-frog": "玻璃蛙",
    "gliding-ant": "滑翔蚁",
    "glowing-firebug": "发光萤火虫",
    "glyptodon": "雕齿兽",
    "goat": "山羊",
    "golden-birdwing": "金鸟翼蝶",
    "golden-line-barbel": "金线鲃",
    "golden-pheasant": "锦鸡",
    "golden-snub-nosed-monkey": "川金丝猴",
    "golden-toad": "金蟾",
    "golden-tree-snake": "金树蛇",
    "goldfish": "金鱼",
    "goose": "鹅",
    "gorilla": "大猩猩",
    "grasshopper": "蚱蜢",
    "great-mormon": "大凤蝶",
    "grebe": "鸊鷉",
    "green-haired-turtle": "绿毛龟",
    "greening-frog": "绿蛙",
    "grey-heron": "苍鹭",
    "grouper": "石斑鱼",
    "grunt-fish": "石鲈",
    "guppy": "孔雀鱼",
    "hadrosaur": "鸭嘴龙",
    "hallucigenia": "怪诞虫",
    "hammerhead-shark": "双髻鲨",
    "hamster": "仓鼠",
    "harvestman": "盲蛛",
    "hazel-grouse": "榛鸡",
    "hedgehog": "刺猬",
    "hesperornis": "黄昏鸟",
    "hippo": "河马",
    "hognose-snake": "猪鼻蛇",
    "honey-badger": "蜜獾",
    "hoopoe": "戴胜",
    "hornbill": "犀鸟",
    "hornet": "胡蜂",
    "horse": "马",
    "horseshoe-crab": "鲎",
    "howler-monkey": "吼猴",
    "huaji-fish": "滑稽鱼",
    "huamei": "画眉",
    "hummingbird": "蜂鸟",
    "hummingbird-moth": "蜂鸟鹰蛾",
    "hyena": "鬣狗",
    "ibis": "鹮",
    "insect": "昆虫",
    "jackal": "胡狼",
    "jamaican-rice-rat": "牙买加稻鼠",
    "jaw-worm": "颚蠕虫",
    "jellyfish": "水母",
    "jerboa": "跳鼠",
    "jumping-spider": "跳蛛",
    "kakapo": "鸮鹦鹉",
    "kangaroo": "袋鼠",
    "katydid": "螽斯",
    "kea": "啄羊鹦鹉",
    "killifish": "鳉鱼",
    "king-crab": "帝王蟹",
    "kingfisher": "翠鸟",
    "kissing-fish": "接吻鱼",
    "knobby-newt": "瘤螈",
    "koala": "考拉",
    "koi": "锦鲤",
    "koi-dragon": "龙鲤",
    "komodo-dragon": "科莫多巨蜥",
    "kookaburra": "笑翠鸟",
    "krill": "磷虾",
    "lacewing": "草蛉",
    "ladybird-parasitoid-wasp": "瓢虫寄生蜂",
    "lamprey": "七鳃鳗",
    "lapwing": "凤头麦鸡",
    "larva": "幼虫",
    "leaf-fly": "叶蝇",
    "leaf-frog": "叶蛙",
    "leaf-shaped-copepod": "叶形桡足",
    "leech": "水蛭",
    "leedsichthys": "利兹鱼",
    "lemming": "旅鼠",
    "lemur": "狐猴",
    "leopard-cat": "豹猫",
    "leopard-shark": "豹纹鲨",
    "liger": "狮虎兽",
    "lion": "狮子",
    "lionfish": "狮子鱼",
    "lizard": "蜥蜴",
    "loach": "泥鳅",
    "lobster": "龙虾",
    "long-eared-jerboa": "长耳跳鼠",
    "long-eared-owl": "长耳鸮",
    "long-necked-dinosaur": "长颈恐龙",
    "long-snouted-marine-reptile": "长吻鱼龙",
    "lungfish": "肺鱼",
    "macaque": "猕猴",
    "magpie": "喜鹊",
    "maine-coon": "缅因猫",
    "malayan-tapir": "马来貘",
    "mammoth": "猛犸象",
    "manatee": "海牛",
    "mandarin-fish": "鳜鱼",
    "mandrill": "山魈",
    "maned-snake": "鬃蛇",
    "mangrove-finch": "红树林树雀",
    "manta-ray": "蝠鲼",
    "mantis-fly": "螳蛉",
    "mantis-shrimp": "螳螂虾",
    "marbled-cat": "石纹猫",
    "marine-iguana": "海鬣蜥",
    "marmoset": "狨猴",
    "marmot": "土拨鼠",
    "marsupial-lion": "袋狮",
    "mealworm": "黄粉虫",
    "meerkat": "狐獴",
    "meng-gui": "蒙鲑",
    "mermaid": "美人鱼",
    "migratory-bird": "候鸟",
    "mimetic-wasp": "拟态蜂",
    "miniature-pig": "迷你猪",
    "minke-whale": "小须鲸",
    "monarch": "帝王蝶",
    "monitor-lizard": "巨蜥",
    "monkey": "猴子",
    "mosasaurus": "沧龙",
    "mosquito": "蚊子",
    "mosquitofish": "食蚊鱼",
    "moth": "蛾子",
    "mouse": "老鼠",
    "mudskipper": "弹涂鱼",
    "mussel": "贻贝",
    "mustelid": "鼬",
    "naked-mole-rat": "裸鼹鼠",
    "narwhal": "独角鲸",
    "nautilus": "鹦鹉螺",
    "needlefish": "针鱼",
    "nightingale": "夜莺",
    "nine-spined-stickleback": "九刺鱼",
    "northern-musk-shrew": "北麝鼩",
    "northern-pintail": "针尾鸭",
    "ocean-sunfish": "翻车鱼",
    "octopus": "章鱼",
    "olm": "洞螈",
    "omeisaurus": "峨眉龙",
    "opossum": "负鼠",
    "orangutan": "红毛猩猩",
    "orca": "虎鲸",
    "orchid-mantis": "兰花螳螂",
    "oriole": "黄鹂",
    "ostrich": "鸵鸟",
    "otter": "水獭",
    "owl": "猫头鹰",
    "oyster": "牡蛎",
    "pacific-saury": "秋刀鱼",
    "pacu": "帕库鱼",
    "pallass-cat": "兔狲",
    "panda": "熊猫",
    "pangolin": "穿山甲",
    "paochan-toad": "泡蟾",
    "papillon": "蝴蝶犬",
    "paradise-flycatcher": "寿带",
    "paradoxical-frog": "奇异蛙",
    "parasitoid-wasp": "寄生蜂",
    "parrot": "鹦鹉",
    "parrotfish": "鹦嘴鱼",
    "passenger-pigeon": "旅鸽",
    "patterned-bamboo-shark": "斑竹鲨",
    "patterned-bird": "斑纹鸟",
    "patterned-frog": "花蛙",
    "peacock": "孔雀",
    "peacock-spider": "孔雀跳蛛",
    "pelican": "鹈鹕",
    "penguin": "企鹅",
    "pig": "猪",
    "pig-nosed-rat": "猪鼻鼠",
    "pig-nosed-turtle": "猪鼻龟",
    "pigeon": "鸽子",
    "piglet": "小猪",
    "pika": "鼠兔",
    "pike": "狗鱼",
    "piranha": "食人鱼",
    "pistol-shrimp": "鼓虾",
    "planarian": "涡虫",
    "platypus": "鸭嘴兽",
    "pleco": "清道夫",
    "plesiosaur": "蛇颈龙",
    "plump-bird": "胖鸟",
    "pocket-shark": "口袋鲨",
    "polar-bear": "北极熊",
    "pomfret": "鲳鱼",
    "pond-snail": "田螺",
    "porcupine": "豪猪",
    "prawn": "对虾",
    "prehistoric-giant-pig": "史前巨猪",
    "prehistoric-otter": "史前水獭",
    "prehistoric-primate": "史前灵长类",
    "proboscis-monkey": "长鼻猴",
    "pterosaur": "翼龙",
    "pufferfish": "河豚",
    "pygmy-cormorant": "侏鸬鹚",
    "python": "蟒",
    "quagga": "斑驴",
    "quokka": "短尾矮袋鼠",
    "rabbit": "兔子",
    "raccoon": "浣熊",
    "raccoon-dog": "貉",
    "rainbow-trout": "虹鳟",
    "rattlesnake": "响尾蛇",
    "ray": "鳐鱼",
    "red-headed-wood-pigeon": "红头林鸽",
    "red-panda": "小熊猫",
    "red-wolf": "红狼",
    "redback-spider": "红背蜘蛛",
    "reed-parrotbill": "震旦鸦雀",
    "reindeer": "驯鹿",
    "rhinoceros": "犀牛",
    "ribbon-winged-lacewing": "丝翅草蛉",
    "ribbon-worm": "纽虫",
    "rice-planthopper": "稻飞虱",
    "ring-tailed-lemur": "环尾狐猴",
    "roadrunner": "走鹃",
    "robber-fly": "盗虻",
    "rocket-frog": "火箭蛙",
    "rooster": "公鸡",
    "rose-tarantula": "玫瑰捕鸟蛛",
    "rove-beetle": "隐翅虫",
    "saber-toothed-tiger": "剑齿虎",
    "saharan-silver-ant": "撒哈拉银蚁",
    "saiga": "高鼻羚羊",
    "sailfish": "旗鱼",
    "salamander": "蝾螈",
    "salmon": "鲑鱼",
    "sand-cat": "沙猫",
    "sand-worm": "沙蚕",
    "sardine": "沙丁鱼",
    "sawfish": "锯鳐",
    "scallop": "扇贝",
    "scaly-foot-snail": "鳞足螺",
    "schistosome": "血吸虫",
    "scorpion": "蝎子",
    "sea-cucumber": "海参",
    "sea-hare": "海兔",
    "sea-lion": "海狮",
    "sea-monkey": "卤虫",
    "sea-otter": "海獭",
    "sea-slug": "海蛞蝓",
    "sea-snake": "海蛇",
    "sea-turtle": "海龟",
    "seabird": "海鸟",
    "seagull": "海鸥",
    "seahorse": "海马",
    "seal": "海豹",
    "serow": "鬣羚",
    "serpent-eagle": "蛇雕",
    "serrasalmid": "食人鲳",
    "serrated-lizard": "锯齿蜥",
    "shar-pei": "沙皮狗",
    "shark": "鲨鱼",
    "sharp-nosed-viper": "尖鼻蝰",
    "sheep": "绵羊",
    "sheepdog": "牧羊犬",
    "shell-creature": "蛤蜊",
    "shrike": "伯劳",
    "shrimp": "虾",
    "shy-bird": "羞怯鸟",
    "sichuan-bush-warbler": "四川树莺",
    "silkworm": "蚕",
    "silver-carp": "鲢鱼",
    "silver-pheasant": "白鹇",
    "skink": "石龙子",
    "sloth": "树懒",
    "slow-loris": "蜂猴",
    "slug": "蛞蝓",
    "snail": "蜗牛",
    "snail-shell": "螺",
    "snake": "蛇",
    "snake-head-butterfly": "蛇头蝶",
    "snake-head-caterpillar": "蛇头虫",
    "snapping-turtle": "鳄龟",
    "snow-leopard": "雪豹",
    "snow-monkey": "日本猕猴",
    "softshell-turtle": "鳖",
    "solenodon": "沟齿鼩",
    "songbird": "鸣禽",
    "south-african-wildebeest": "南非角马",
    "sparrow": "麻雀",
    "spectacled-bear": "眼镜熊",
    "sperm-whale": "抹香鲸",
    "spider": "蜘蛛",
    "spider-crab": "蜘蛛蟹",
    "spiny-fish": "刺鳍鱼",
    "spiny-lizard": "刺蜥",
    "spiny-stink-bug": "刺蝽",
    "spiral-gill-worm": "旋鳃虫",
    "sponge": "海绵",
    "spotted-conch": "斑点海螺",
    "spotted-tuatara": "斑点楔齿蜥",
    "squid": "鱿鱼",
    "squirrel": "松鼠",
    "star-nosed-mole": "星鼻鼹",
    "star-tortoise": "星龟",
    "starfish": "海星",
    "starling": "椋鸟",
    "stick-insect": "竹节虫",
    "stingray": "魟鱼",
    "stink-bug": "椿象",
    "stonefish": "石头鱼",
    "stream-frog": "溪蛙",
    "striped-snake": "条纹蛇",
    "striped-spider": "条纹蛛",
    "stygimoloch": "冥河龙",
    "suckerfish": "䲟鱼",
    "sunfish": "太阳鱼",
    "surinam-toad": "苏里南蟾",
    "swallow": "燕子",
    "swift": "雨燕",
    "tadpole": "蝌蚪",
    "takin": "羚牛",
    "tapir": "貘",
    "tardigrade": "水熊虫",
    "tasmanian-devil": "袋獾",
    "termite": "白蚁",
    "thylacine": "袋狼",
    "tibetan-antelope": "藏羚",
    "tibetan-macaque": "藏酋猴",
    "tibetan-mastiff": "藏獒",
    "tick": "蜱虫",
    "tiger": "老虎",
    "tiger-shrike": "虎纹伯劳",
    "tit": "山雀",
    "toad": "蟾蜍",
    "torrent-catfish": "急流鲶",
    "totoro": "龙猫",
    "toxoplasma": "弓形虫",
    "transparent-fish": "透明鱼",
    "tree-frog": "树蛙",
    "tree-lobster": "树龙虾",
    "trilobite": "三叶虫",
    "triops": "鲎虫",
    "triple-star-worm": "三星虫",
    "tropical-conch": "热带海螺",
    "tuna": "金枪鱼",
    "turkey": "火鸡",
    "turtle": "乌龟",
    "tusked-elephant": "长牙象",
    "tylosaurus": "海王龙",
    "tyrannosaurus": "霸王龙",
    "urmia-gull": "遗鸥",
    "vampire-bat": "吸血蝠",
    "vaquita": "小头鼠海豚",
    "velociraptor": "伶盗龙",
    "vietnamese-mossy-frog": "越南苔蛙",
    "viper": "蝰蛇",
    "visayan-warty-pig": "米沙鄢疣猪",
    "viscacha": "山绒鼠",
    "vole": "田鼠",
    "vulture": "秃鹫",
    "walrus": "海象",
    "warthog": "疣猪",
    "wasp": "黄蜂",
    "water-buffalo": "水牛",
    "water-spider": "水蜘蛛",
    "wattled-crow": "肉垂鸦",
    "weasel": "黄鼬",
    "whale": "鲸鱼",
    "whale-shark": "鲸鲨",
    "white-breasted-waterhen": "白胸苦恶鸟",
    "white-footed-mouse": "白足鼠",
    "white-rumped-munia": "白腰文鸟",
    "wild-boar": "野猪",
    "wildcat": "野猫",
    "winged-raptor": "有翼猛禽",
    "wolf": "狼",
    "wolfdog": "狼狗",
    "wood-cockroach": "木蠊",
    "wood-pigeon": "林鸽",
    "woodpecker": "啄木鸟",
    "worm": "蠕虫",
    "yak": "牦牛",
    "yangtze-alligator": "扬子鳄",
    "yangtze-giant-softshell": "斑鳖",
    "yellow-bellied-water-snake": "黄腹水蛇",
    "yellow-breasted-bunting": "黄胸鹀",
    "yellow-croaker": "黄姑鱼",
    "yeti-crab": "雪人蟹",
    "zebra": "斑马",
    "zebra-finch": "斑胸草雀",
    "zebrafish": "斑马鱼",
    "zorapteran": "缺翅虫",
}

# 额外的中文别名，用来覆盖口语说法（搜「小强」也能找到蟑螂）。
ALIASES = {
    "african-golden-wolf": ["金狼"],
    "african-wild-dog": ["非洲猎犬"],
    "alligator-gar": ["雀鳝"],
    "andean-toad": ["安第斯蟾蜍"],
    "angelfish": ["燕鱼"],
    "angora-rabbit": ["长毛兔"],
    "ant": ["小蚂蚁"],
    "ape": ["猩猩", "类人猿"],
    "aphid": ["腻虫"],
    "archerfish": ["喷水鱼"],
    "arowana": ["金龙鱼"],
    "atlas-moth": ["乌桕大蚕蛾"],
    "axolotl": ["六角恐龙", "美西螈"],
    "baiji": ["白鳍豚"],
    "bark-spider": ["树皮蜘蛛"],
    "basilosaurus": ["械齿鲸"],
    "bat": ["小蝙蝠"],
    "bear": ["小熊"],
    "beaver": ["海狸"],
    "bedbug": ["床虱"],
    "bee": ["小蜜蜂"],
    "beelzebufo": ["魔王蛙"],
    "betta": ["泰国斗鱼"],
    "bighead-carp": ["胖头鱼"],
    "bird-of-paradise": ["天堂鸟"],
    "bisuo-bird": ["冠尾鸟"],
    "black-snub-nosed-monkey": ["仰鼻猴", "黑金丝猴"],
    "black-widow": ["黑寡妇"],
    "bornean-rhinoceros": ["婆罗洲犀牛"],
    "bumblebee": ["大黄蜂"],
    "butterfly": ["蝶"],
    "c-elegans": ["线虫"],
    "canada-goose": ["加拿大黑雁"],
    "carp": ["鲤"],
    "carpenter-ant": ["木蚁"],
    "carrion-beetle": ["食尸甲"],
    "cat": ["猫咪", "小猫"],
    "caterpillar": ["毛虫"],
    "centipede": ["百足虫"],
    "chicken": ["小鸡", "母鸡"],
    "chinchilla": ["栗鼠"],
    "chinese-crested-tern": ["神话之鸟"],
    "chinese-softshell-turtle": ["甲鱼"],
    "chinese-sturgeon": ["鲟鱼"],
    "cicada": ["知了"],
    "cichlid": ["丽鱼"],
    "civet": ["白鼻狸"],
    "clam": ["花蛤"],
    "clouded-pike-cichlid": ["狗鱼鲷"],
    "clownfish": ["海葵鱼"],
    "cockroach": ["小强"],
    "coffee-berry-borer": ["咖啡果甲虫"],
    "colugo": ["猫猴"],
    "conch-snail": ["海螺"],
    "cordyceps": ["虫草"],
    "cow": ["黄牛"],
    "coyote": ["北美狼"],
    "coypu": ["河狸鼠"],
    "crab": ["蟹", "大闸蟹"],
    "crag-martin": ["崖燕"],
    "crested-ibis": ["朱鹭"],
    "cricket": ["蛐蛐"],
    "crocodile": ["鳄"],
    "crocodile-mascot": ["鳄鱼卡通"],
    "crow": ["老鸹"],
    "crown-of-thorns-starfish": ["长棘海星"],
    "cuckoo": ["布谷鸟"],
    "dead-leaf-butterfly": ["枯叶蛱蝶"],
    "deaths-head-hawkmoth": ["人面天蛾"],
    "dhole": ["红狗", "亚洲野犬"],
    "dinosaur": ["霸王龙", "龙"],
    "dog": ["犬", "小狗"],
    "dolphin": ["小海豚"],
    "donkey": ["毛驴"],
    "dragon": ["中国龙"],
    "duck": ["鸭"],
    "earthworm": ["地龙"],
    "elephant": ["象"],
    "eurypterid": ["海蝎"],
    "fairywren": ["鹩莺"],
    "falcon": ["隼"],
    "finless-porpoise": ["江猪"],
    "fishing-cat": ["钓鱼猫"],
    "flame-bird": ["火鸟"],
    "flatworm": ["扁形动物"],
    "fly": ["蝇", "小苍蝇"],
    "fox": ["小狐狸"],
    "frog": ["蛙", "田鸡"],
    "fulmar": ["管鼻鹱"],
    "funnel-web-spider": ["漏斗蛛"],
    "gambian-pouched-rat": ["冈比亚袋鼠", "巨鼠"],
    "giant-clam": ["砗磲"],
    "giant-dobsonfly": ["齿蛉"],
    "giant-salamander": ["娃娃鱼"],
    "giant-snail": ["非洲大蜗牛"],
    "giant-water-bug": ["桂花蝉"],
    "giraffe": ["鹿"],
    "golden-pheasant": ["红腹锦鸡"],
    "golden-snub-nosed-monkey": ["金丝猴", "金仰鼻猴"],
    "golden-tree-snake": ["金色树蛇"],
    "gorilla": ["猩猩"],
    "grasshopper": ["蚂蚱"],
    "great-mormon": ["美凤蝶"],
    "hammerhead-shark": ["锤头鲨"],
    "hamster": ["小仓鼠"],
    "harvestman": ["长脚盲蛛"],
    "hazel-grouse": ["花尾榛鸡"],
    "honey-badger": ["平头哥"],
    "hornet": ["马蜂"],
    "horse": ["骏马"],
    "horseshoe-crab": ["马蹄蟹"],
    "huaji-fish": ["圆鳍鱼"],
    "hummingbird-moth": ["蜂鸟蛾"],
    "hyena": ["土狼"],
    "jackal": ["豺狼"],
    "jellyfish": ["海蜇"],
    "kakapo": ["鸮面鹦鹉"],
    "kangaroo": ["小袋鼠"],
    "king-crab": ["阿拉斯加帝王蟹"],
    "kingfisher": ["鱼狗"],
    "kissing-fish": ["吻鱼"],
    "koala": ["树袋熊"],
    "koi-dragon": ["锦鲤龙"],
    "komodo-dragon": ["科莫多龙"],
    "ladybird-parasitoid-wasp": ["瓢虫茧蜂"],
    "lamprey": ["七星鳗"],
    "lapwing": ["田凫"],
    "leaf-shaped-copepod": ["桡足类"],
    "leech": ["蚂蟥"],
    "liger": ["狮虎"],
    "lion": ["狮"],
    "lionfish": ["蓑鲉"],
    "lizard": ["四脚蛇"],
    "long-eared-owl": ["长耳猫头鹰"],
    "mammoth": ["长毛象"],
    "mandarin-fish": ["桂花鱼"],
    "mandrill": ["鬼狒"],
    "manta-ray": ["魔鬼鱼"],
    "mantis-shrimp": ["皮皮虾"],
    "marmoset": ["绢毛猴"],
    "marmot": ["旱獭"],
    "mealworm": ["面包虫"],
    "miniature-pig": ["小香猪"],
    "monarch": ["黑脉金斑蝶"],
    "monkey": ["猴"],
    "mosquito": ["小蚊子"],
    "moth": ["飞蛾"],
    "mouse": ["鼠", "小老鼠"],
    "mudskipper": ["跳跳鱼"],
    "mussel": ["淡菜"],
    "mustelid": ["鼬科"],
    "narwhal": ["一角鲸"],
    "octopus": ["八爪鱼"],
    "orangutan": ["猩猩"],
    "orca": ["杀人鲸"],
    "otter": ["海獭", "獭"],
    "owl": ["夜猫子"],
    "oyster": ["生蚝"],
    "pacu": ["锯腹脂鲤"],
    "panda": ["大熊猫", "猫熊"],
    "pangolin": ["鲮鲤"],
    "paochan-toad": ["疱蟾"],
    "parrot": ["鹦哥"],
    "patterned-bird": ["花鸟"],
    "penguin": ["小企鹅"],
    "pig": ["小猪"],
    "pigeon": ["白鸽"],
    "piranha": ["水虎鱼"],
    "pleco": ["清道夫鱼"],
    "polar-bear": ["白熊", "熊"],
    "pomfret": ["平鱼"],
    "pond-snail": ["塘螺"],
    "prawn": ["明虾"],
    "proboscis-monkey": ["长鼻猿"],
    "pufferfish": ["河鲀"],
    "pygmy-cormorant": ["小鸬鹚"],
    "python": ["岩蟒"],
    "quagga": ["拟斑马"],
    "rabbit": ["兔", "小兔"],
    "raccoon-dog": ["貉子"],
    "red-panda": ["红熊猫"],
    "red-wolf": ["红太狼"],
    "redback-spider": ["红背蛛"],
    "reed-parrotbill": ["鸦雀"],
    "roadrunner": ["哔哔鸟"],
    "rooster": ["雄鸡"],
    "saiga": ["赛加羚羊"],
    "salmon": ["三文鱼"],
    "sand-worm": ["沙虫"],
    "sea-monkey": ["丰年虾", "海猴子"],
    "sea-slug": ["海兔"],
    "sea-turtle": ["绿海龟"],
    "serrasalmid": ["脂鲤"],
    "shar-pei": ["沙皮"],
    "shark": ["鲨"],
    "sheep": ["羊", "小羊"],
    "shell-creature": ["贝壳"],
    "shrimp": ["小虾"],
    "silkworm": ["蚕宝宝"],
    "silver-carp": ["白鲢"],
    "silver-pheasant": ["银鸡"],
    "sloth": ["树獭"],
    "slug": ["鼻涕虫"],
    "snail": ["小蜗牛"],
    "snail-shell": ["田螺"],
    "snake": ["蟒蛇", "小蛇"],
    "snake-head-butterfly": ["蛇头蛾"],
    "snapping-turtle": ["鳄鱼龟", "小鳄龟"],
    "snow-monkey": ["雪猴"],
    "south-african-wildebeest": ["蓝角马"],
    "sparrow": ["家雀"],
    "spider": ["小蜘蛛"],
    "spiny-lizard": ["强棱蜥"],
    "squirrel": ["小松鼠"],
    "star-nosed-mole": ["星鼻鼹鼠"],
    "stingray": ["黄貂鱼"],
    "stink-bug": ["臭大姐"],
    "stonefish": ["毒鲉"],
    "suckerfish": ["吸盘鱼", "吸盘鲨"],
    "surinam-toad": ["苏里南负子蟾", "负子蟾"],
    "takin": ["扭角羚"],
    "tardigrade": ["缓步动物"],
    "tasmanian-devil": ["塔斯马尼亚恶魔"],
    "tibetan-antelope": ["藏羚羊"],
    "tibetan-macaque": ["藏猕猴"],
    "tick": ["蜱"],
    "tiger": ["虎"],
    "toad": ["癞蛤蟆"],
    "totoro": ["豆豆龙", "托托罗"],
    "toxoplasma": ["弓形体"],
    "triops": ["三眼恐龙虾"],
    "tuna": ["吞拿鱼"],
    "turtle": ["龟", "海龟"],
    "tyrannosaurus": ["暴龙"],
    "vaquita": ["加湾鼠海豚"],
    "velociraptor": ["迅猛龙"],
    "vietnamese-mossy-frog": ["苔蛙"],
    "visayan-warty-pig": ["菲律宾疣猪"],
    "vole": ["野田鼠"],
    "water-spider": ["水蛛"],
    "wattled-crow": ["肉垂乌鸦"],
    "weasel": ["黄鼠狼"],
    "whale": ["鲸"],
    "white-rumped-munia": ["禾雀"],
    "winged-raptor": ["翼猛禽"],
    "wolfdog": ["狼", "狼犬"],
    "yangtze-alligator": ["鼍"],
    "yangtze-giant-softshell": ["扬子鳖"],
    "yeti-crab": ["基瓦蟹"],
    "zebra-finch": ["斑马雀"],
}

# 目录名 → 拼音。每项是「全拼 + 首字母缩写」，搜索时都能命中。
# 全拼按中文名逐字拼，缩写取每个字的声母（大猩猩 → daxingxing / dxx）。
PINYIN = {
    "african-golden-wolf": ["feizhoujinlang", "fzjl"],
    "african-penguin": ["feizhouqie", "fzqe"],
    "african-spiny-mouse": ["feizhoucishu", "fzcs"],
    "african-wild-dog": ["feizhouyequan", "fzyq"],
    "albatross": ["xintianweng", "xtw"],
    "alligator-gar": ["equeshan", "eqs"],
    "alpaca": ["yangtuo", "yt"],
    "andean-toad": ["andisichan", "adsc"],
    "angelfish": ["shenxianyu", "sxy"],
    "anglerfish": ["ankan", "ak"],
    "angora-rabbit": ["angelatu", "aglt"],
    "ankylosaurus": ["jialong", "jl"],
    "anomalocaris": ["qixia", "qx"],
    "ant": ["mayi", "my"],
    "ant-leaf": ["qieyeyi", "qyy"],
    "ant-spider": ["yizhu", "yz"],
    "antelope": ["lingyang", "ly"],
    "ape": ["yuan", "y"],
    "aphid": ["yachong", "yc"],
    "archaeopteryx": ["shizuniao", "szn"],
    "archerfish": ["sheshuiyu", "ssy"],
    "armadillo": ["qiuyu", "qy"],
    "armored-fish": ["jiazhouyu", "jzy"],
    "arowana": ["longyu", "ly"],
    "asian-openbill": ["qianzuiguan", "qzg"],
    "atlantic-wolffish": ["daxiyanglangyu", "dxyly"],
    "atlas-moth": ["huange", "he"],
    "axolotl": ["moxigedunkouyuan", "mxgdky"],
    "babirusa": ["lutun", "lt"],
    "baboon": ["feifei", "ff"],
    "bactrian-camel": ["shuangfengtuo", "sft"],
    "badger": ["huan", "h"],
    "baiji": ["baijitun", "bjt"],
    "bar-headed-goose": ["bantouyan", "bty"],
    "bark-spider": ["shupizhu", "spz"],
    "barnacle": ["tenghu", "th"],
    "barrel-jellyfish": ["tongshuimu", "tsm"],
    "basilosaurus": ["longwangjing", "lwj"],
    "basking-shark": ["laosha", "ls"],
    "bat": ["bianfu", "bf"],
    "bear": ["xiong", "x"],
    "beaver": ["heli", "hl"],
    "bedbug": ["chouchong", "cc"],
    "bee": ["mifeng", "mf"],
    "bee-eater": ["fenghu", "fh"],
    "beelzebufo": ["moguiwa", "mgw"],
    "beetle": ["jiachong", "jc"],
    "beluga": ["baijing", "bj"],
    "betta": ["douyu", "dy"],
    "bichir": ["duoqiyu", "dqy"],
    "bighead-carp": ["yongyu", "yy"],
    "bird": ["niao", "n"],
    "bird-of-paradise": ["jileniao", "jln"],
    "bisuo-bird": ["bisuoniao", "bsn"],
    "black-snub-nosed-monkey": ["dianjinsihou", "djsh"],
    "black-soldier-fly": ["heishuimeng", "hsm"],
    "black-stork": ["heiguan", "hg"],
    "black-widow": ["heimafuzhu", "hmfz"],
    "blind-snake": ["mangshe", "ms"],
    "blobfish": ["shuidiyu", "sdy"],
    "blue-jay": ["guanlanya", "gly"],
    "bobtail-cat": ["duanweimao", "dwm"],
    "bornean-rhinoceros": ["poluozhouxi", "plzx"],
    "bowhead-whale": ["gongtoujing", "gtj"],
    "brazilian-murex": ["baxiguluo", "bxgl"],
    "brazilian-wandering-spider": ["baxiyouzouzhu", "bxyzz"],
    "brontosaurus": ["leilong", "ll"],
    "bumblebee": ["xiongfeng", "xf"],
    "bumpy-toad": ["youchan", "yc"],
    "burying-beetle": ["zangjia", "zj"],
    "butterfly": ["hudie", "hd"],
    "c-elegans": ["xiuliyinzhangxianchong", "xlyzxc"],
    "caddisfly": ["shie", "se"],
    "caecilian": ["yinyuan", "yy"],
    "california-condor": ["jiazhoushenjiu", "jzsj"],
    "camel": ["luotuo", "lt"],
    "camel-cricket": ["luotuoxishuai", "ltxs"],
    "canada-goose": ["jianadayen", "jnady"],
    "capuchin": ["juanweihou", "jwh"],
    "carp": ["liyu", "ly"],
    "carpenter-ant": ["mujiangyi", "mjy"],
    "carrion-beetle": ["shijia", "sj"],
    "cat": ["mao", "m"],
    "caterpillar": ["maomaochong", "mmc"],
    "catfish": ["nianyu", "ny"],
    "cave-lion": ["dongshi", "ds"],
    "centipede": ["wugong", "wg"],
    "cheetah": ["liebao", "lb"],
    "chicken": ["ji", "j"],
    "chihuahua": ["jiwawa", "jww"],
    "chilean-recluse": ["zhiliyinzu", "zlyz"],
    "chinchilla": ["maosishu", "mss"],
    "chinese-crested-tern": ["zhonghuafengtouyanou", "zhfty"],
    "chinese-pond-turtle": ["zhonghuacaogui", "zhcg"],
    "chinese-softshell-turtle": ["zhonghuabie", "zhb"],
    "chinese-sturgeon": ["zhonghuaxun", "zhx"],
    "chiton": ["shibie", "sb"],
    "cicada": ["chan", "c"],
    "cichlid": ["cidiao", "cd"],
    "civet": ["lingmao", "lm"],
    "clam": ["geli", "gl"],
    "climbing-perch": ["panlu", "pl"],
    "clouded-leopard": ["yunbao", "yb"],
    "clouded-pike-cichlid": ["yunbangouyudiao", "ybgyd"],
    "clownfish": ["xiaochouyu", "xcy"],
    "cobra": ["yanjingshe", "yjs"],
    "cockatoo": ["fengtouyingwu", "ftyw"],
    "cockroach": ["zhanglang", "zl"],
    "cod": ["xueyu", "xy"],
    "coelacanth": ["qiangjiyu", "qjy"],
    "coffee-berry-borer": ["kafeiguoxiaodu", "kfgxd"],
    "color-changing-frog": ["biansewa", "bsw"],
    "colorado-river-toad": ["keluoladuohechan", "kldhc"],
    "colugo": ["wuhou", "wh"],
    "comb-jelly": ["zhishuimu", "zsm"],
    "conch-snail": ["fengluo", "fl"],
    "coral-reef": ["shanhujiao", "shj"],
    "cordyceps": ["dongchongxiacao", "dcxc"],
    "cow": ["niu", "n"],
    "coyote": ["jiaolang", "jl"],
    "coypu": ["hailishu", "hls"],
    "crab": ["pangxie", "px"],
    "crab-spider": ["xiezhu", "xz"],
    "crag-martin": ["yashayan", "ysy"],
    "crayfish": ["xiaolongxia", "xlx"],
    "crested-curved-bill-bird": ["guanwanzuiniao", "gwzn"],
    "crested-ibis": ["zhuhuan", "zh"],
    "cricket": ["xishuai", "xs"],
    "crocodile": ["eyu", "ey"],
    "crocodile-mascot": ["katonge", "kte"],
    "crow": ["wuya", "wy"],
    "crown-of-thorns-starfish": ["jiguanhaixing", "jghx"],
    "cuckoo": ["dujuan", "dj"],
    "dairy-cow": ["nainiu", "nn"],
    "dalmatian-pelican": ["banzuitihu", "bzth"],
    "daphnia": ["shuizao", "sz"],
    "darkling-beetle": ["nibujia", "nbj"],
    "dead-leaf-butterfly": ["kuyedie", "kyd"],
    "deaths-head-hawkmoth": ["kuloutiane", "klte"],
    "deep-sea-barnacle": ["shenhaitenghu", "shth"],
    "deep-sea-isopod": ["shenhaijuzuchong", "shjz"],
    "deer": ["lu", "l"],
    "desert-rain-frog": ["shamoyuwa", "smyw"],
    "desert-spider": ["shamozhu", "smz"],
    "desert-tortoise": ["shamolutugui", "smltg"],
    "dhole": ["chai", "c"],
    "dinofelis": ["kongmao", "km"],
    "dinosaur": ["konglong", "kl"],
    "dodo": ["duduniao", "ddn"],
    "dog": ["gou", "g"],
    "dollarbird": ["sanbaoniao", "sbn"],
    "dolphin": ["haitun", "ht"],
    "dong-tao-rooster": ["dongtaoji", "dtj"],
    "donkey": ["lv", "l"],
    "dragon": ["long", "l"],
    "dragonfly": ["qingting", "qt"],
    "duck": ["yazi", "yz"],
    "dust-mite": ["chenman", "cm"],
    "eagle": ["ying", "y"],
    "earthworm": ["qiuyin", "qy"],
    "eel": ["manyu", "my"],
    "egret": ["bailu", "bl"],
    "electric-eel": ["dianman", "dm"],
    "elephant": ["daxiang", "dx"],
    "elephant-seal": ["xianghaibao", "xhb"],
    "elephant-shrew": ["xiangqu", "xq"],
    "emperor-penguin": ["diqie", "dqe"],
    "eurypterid": ["banzuhou", "bzh"],
    "fairywren": ["xiweiliaoying", "xwly"],
    "falcon": ["lieying", "ly"],
    "fallow-deer": ["tianlu", "tl"],
    "feathered-dinosaur": ["yulong", "yl"],
    "ferret": ["xuediao", "xd"],
    "fiddler-crab": ["zhaochaoxie", "zcx"],
    "field-civet": ["tianyelingmao", "tylm"],
    "finless-porpoise": ["jiangtun", "jt"],
    "firefly": ["yinghuochong", "yhc"],
    "fish": ["yu", "y"],
    "fish-mascot": ["katongyu", "kty"],
    "fishing-cat": ["yumao", "ym"],
    "fishing-spider": ["buyuzhu", "byz"],
    "flame-bird": ["huoyanniao", "hyn"],
    "flamingo": ["huolieniao", "hln"],
    "flatworm": ["bianchong", "bc"],
    "flea": ["tiaozao", "tz"],
    "flower-crab-spider": ["huaxiezhu", "hxz"],
    "flowerhorn": ["luohanyu", "lhy"],
    "fly": ["cangying", "cy"],
    "fly-catching-ant": ["buyingyi", "byy"],
    "flying-cat": ["feimao", "fm"],
    "flying-fish": ["feiyu", "fy"],
    "fork-tailed-drongo": ["chaweijuanwei", "cwjw"],
    "fox": ["huli", "hl"],
    "frilled-shark": ["zhousaisha", "zss"],
    "frog": ["qingwa", "qw"],
    "fruit-fly": ["guoying", "gy"],
    "fulmar": ["baofenghu", "bfh"],
    "funnel-web-spider": ["loudouwangzhu", "ldwz"],
    "galapagos-centipede": ["jialapagesiwugong", "jlpgswg"],
    "galapagos-tortoise": ["jialapagesixianggui", "jlpg"],
    "gambian-pouched-rat": ["feizhoujushu", "fzjs"],
    "gecko": ["bihu", "bh"],
    "giant-bird": ["juniao", "jn"],
    "giant-cheeked-reptile": ["jujialong", "jjl"],
    "giant-clam": ["dachequ", "dcq"],
    "giant-dobsonfly": ["juchiling", "jcl"],
    "giant-jaw-ant": ["jueyi", "je"],
    "giant-python": ["wangwenmang", "wwm"],
    "giant-salamander": ["dani", "dn"],
    "giant-snail": ["dawoniu", "dwn"],
    "giant-water-bug": ["tianbie", "tb"],
    "gibbon": ["changbiyuan", "cby"],
    "giraffe": ["changjinglu", "cjl"],
    "glass-frog": ["boliwa", "blw"],
    "gliding-ant": ["huaxiangyi", "hxy"],
    "glowing-firebug": ["faguangyinghuochong", "fgyhc"],
    "glyptodon": ["diaochishou", "dcs"],
    "goat": ["shanyang", "sy"],
    "golden-birdwing": ["jinniaoyidie", "jnyd"],
    "golden-line-barbel": ["jinxianba", "jxb"],
    "golden-pheasant": ["jinji", "jj"],
    "golden-snub-nosed-monkey": ["chuanjinsihou", "cjsh"],
    "golden-toad": ["jinchan", "jc"],
    "golden-tree-snake": ["jinshushe", "jss"],
    "goldfish": ["jinyu", "jy"],
    "goose": ["e", "e"],
    "gorilla": ["daxingxing", "dxx"],
    "grasshopper": ["zhameng", "zm"],
    "great-mormon": ["dafengdie", "dfd"],
    "grebe": ["pipi", "pp"],
    "green-haired-turtle": ["lvmaogui", "lmg"],
    "greening-frog": ["lvwa", "lw"],
    "grey-heron": ["canglu", "cl"],
    "grouper": ["shibanyu", "sby"],
    "grunt-fish": ["shilu", "sl"],
    "guppy": ["kongqueyu", "kqy"],
    "hadrosaur": ["yazuilong", "yzl"],
    "hallucigenia": ["guaidanchong", "gdc"],
    "hammerhead-shark": ["shuangjisha", "sjs"],
    "hamster": ["cangshu", "cs"],
    "harvestman": ["mangzhu", "mz"],
    "hazel-grouse": ["zhenji", "zj"],
    "hedgehog": ["ciwei", "cw"],
    "hesperornis": ["huanghunniao", "hhn"],
    "hippo": ["hema", "hm"],
    "hognose-snake": ["zhubishe", "zbs"],
    "honey-badger": ["mihuan", "mh"],
    "hoopoe": ["daisheng", "ds"],
    "hornbill": ["xiniao", "xn"],
    "hornet": ["hufeng", "hf"],
    "horse": ["ma", "m"],
    "horseshoe-crab": ["hou", "h"],
    "howler-monkey": ["houhou", "hh"],
    "huaji-fish": ["huajiyu", "hjy"],
    "huamei": ["huamei", "hm"],
    "hummingbird": ["fengniao", "fn"],
    "hummingbird-moth": ["fengniaoyinge", "fnye"],
    "hyena": ["liegou", "lg"],
    "ibis": ["huan", "h"],
    "insect": ["kunchong", "kc"],
    "jackal": ["hulang", "hl"],
    "jamaican-rice-rat": ["yamaijiadaoshu", "ymjds"],
    "jaw-worm": ["eruchong", "erc"],
    "jellyfish": ["shuimu", "sm"],
    "jerboa": ["tiaoshu", "ts"],
    "jumping-spider": ["tiaozhu", "tz"],
    "kakapo": ["xiaoyingwu", "xyw"],
    "kangaroo": ["daishu", "ds"],
    "katydid": ["zhongsi", "zs"],
    "kea": ["zhuoyangyingwu", "zyyw"],
    "killifish": ["jiangyu", "jy"],
    "king-crab": ["diwangxie", "dwx"],
    "kingfisher": ["cuiniao", "cn"],
    "kissing-fish": ["jiewenyu", "jwy"],
    "knobby-newt": ["liuyuan", "ly"],
    "koala": ["kaola", "kl"],
    "koi": ["jinli", "jl"],
    "koi-dragon": ["longli", "ll"],
    "komodo-dragon": ["kemoduojuxi", "kmdjx"],
    "kookaburra": ["xiaocuiniao", "xcn"],
    "krill": ["linxia", "lx"],
    "lacewing": ["caoling", "cl"],
    "ladybird-parasitoid-wasp": ["piaochongjishengfeng", "pcjsf"],
    "lamprey": ["qisaiman", "qsm"],
    "lapwing": ["fengtoumaiji", "ftmj"],
    "larva": ["youchong", "yc"],
    "leaf-fly": ["yeying", "yy"],
    "leaf-frog": ["yewa", "yw"],
    "leaf-shaped-copepod": ["yexingnaozu", "yxnz"],
    "leech": ["shuizhi", "sz"],
    "leedsichthys": ["liziyu", "lzy"],
    "lemming": ["lvshu", "ls"],
    "lemur": ["huhou", "hh"],
    "leopard-cat": ["baomao", "bm"],
    "leopard-shark": ["baowensha", "bws"],
    "liger": ["shihushou", "shs"],
    "lion": ["shizi", "sz"],
    "lionfish": ["shiziyu", "szy"],
    "lizard": ["xiyi", "xy"],
    "loach": ["niqiu", "nq"],
    "lobster": ["longxia", "lx"],
    "long-eared-jerboa": ["changertiaoshu", "cets"],
    "long-eared-owl": ["changerexiao", "cex"],
    "long-necked-dinosaur": ["changjingkonglong", "cjkl"],
    "long-snouted-marine-reptile": ["changwenyulong", "cwyl"],
    "lungfish": ["feiyu", "fy"],
    "macaque": ["mihou", "mh"],
    "magpie": ["xique", "xq"],
    "maine-coon": ["mianyinmao", "mym"],
    "malayan-tapir": ["malaimo", "mlm"],
    "mammoth": ["mengmaxiang", "mmx"],
    "manatee": ["hainiu", "hn"],
    "mandarin-fish": ["guiyu", "gy"],
    "mandrill": ["shanxiao", "sx"],
    "maned-snake": ["zongshe", "zs"],
    "mangrove-finch": ["hongshulinshuque", "hslsq"],
    "manta-ray": ["fufen", "ff"],
    "mantis-fly": ["tangling", "tl"],
    "mantis-shrimp": ["tanglangxia", "tlx"],
    "marbled-cat": ["shiwenmao", "swm"],
    "marine-iguana": ["hailiexi", "hlx"],
    "marmoset": ["ronghou", "rh"],
    "marmot": ["tuboshu", "tbs"],
    "marsupial-lion": ["daishi", "ds"],
    "mealworm": ["huangfenchong", "hfc"],
    "meerkat": ["humeng", "hm"],
    "meng-gui": ["menggui", "mg"],
    "mermaid": ["meirenyu", "mry"],
    "migratory-bird": ["houniao", "hn"],
    "mimetic-wasp": ["nitaifeng", "ntf"],
    "miniature-pig": ["minizhu", "mnz"],
    "minke-whale": ["xiaoxujing", "xxj"],
    "monarch": ["diwangdie", "dwd"],
    "monitor-lizard": ["juxi", "jx"],
    "monkey": ["houzi", "hz"],
    "mosasaurus": ["canglong", "cl"],
    "mosquito": ["wenzi", "wz"],
    "mosquitofish": ["shiwenyu", "swy"],
    "moth": ["ezi", "ez"],
    "mouse": ["laoshu", "ls"],
    "mudskipper": ["tantuyu", "tty"],
    "mussel": ["yibei", "yb"],
    "mustelid": ["you", "y"],
    "naked-mole-rat": ["luoyanshu", "lys"],
    "narwhal": ["dujiaojing", "djj"],
    "nautilus": ["yingwuluo", "ywl"],
    "needlefish": ["zhenyu", "zy"],
    "nightingale": ["yeying", "yy"],
    "nine-spined-stickleback": ["jiuciyu", "jcy"],
    "northern-musk-shrew": ["beishequ", "bsq"],
    "northern-pintail": ["zhenweiya", "zwy"],
    "ocean-sunfish": ["fancheyu", "fcy"],
    "octopus": ["zhangyu", "zy"],
    "olm": ["dongyuan", "dy"],
    "omeisaurus": ["emeilong", "eml"],
    "opossum": ["fushu", "fs"],
    "orangutan": ["hongmaoxingxing", "hmxx"],
    "orca": ["hujing", "hj"],
    "orchid-mantis": ["lanhuatanglang", "lhtl"],
    "oriole": ["huangli", "hl"],
    "ostrich": ["tuoniao", "tn"],
    "otter": ["shuita", "st"],
    "owl": ["maotouying", "mty"],
    "oyster": ["muli", "ml"],
    "pacific-saury": ["qiudaoyu", "qdy"],
    "pacu": ["pakuyu", "pky"],
    "pallass-cat": ["tusun", "ts"],
    "panda": ["xiongmao", "xiong", "xm"],
    "pangolin": ["chuanshanjia", "csj"],
    "paochan-toad": ["paochan", "pc"],
    "papillon": ["hudiequan", "hdq"],
    "paradise-flycatcher": ["shoudai", "sd"],
    "paradoxical-frog": ["qiyiwa", "qyw"],
    "parasitoid-wasp": ["jishengfeng", "jsf"],
    "parrot": ["yingwu", "yw"],
    "parrotfish": ["yingzuiyu", "yzy"],
    "passenger-pigeon": ["lvge", "lg"],
    "patterned-bamboo-shark": ["banzhusha", "bzs"],
    "patterned-bird": ["banwenniao", "bwn"],
    "patterned-frog": ["huawa", "hw"],
    "peacock": ["kongque", "kq"],
    "peacock-spider": ["kongquetiaozhu", "kqtz"],
    "pelican": ["tihu", "th"],
    "penguin": ["qie", "qe"],
    "pig": ["zhu", "z"],
    "pig-nosed-rat": ["zhubishu", "zbs"],
    "pig-nosed-turtle": ["zhubigui", "zbg"],
    "pigeon": ["gezi", "gz"],
    "piglet": ["xiaozhu", "xz"],
    "pika": ["shutu", "st"],
    "pike": ["gouyu", "gy"],
    "piranha": ["shirenyu", "sry"],
    "pistol-shrimp": ["guxia", "gx"],
    "planarian": ["wochong", "wc"],
    "platypus": ["yazuishou", "yzs"],
    "pleco": ["qingdaofu", "qdf"],
    "plesiosaur": ["shejinglong", "sjl"],
    "plump-bird": ["pangniao", "pn"],
    "pocket-shark": ["koudaisha", "kds"],
    "polar-bear": ["beijixiong", "bjx"],
    "pomfret": ["changyu", "cy"],
    "pond-snail": ["tianluo", "tl"],
    "porcupine": ["haozhu", "hz"],
    "prawn": ["duixia", "dx"],
    "prehistoric-giant-pig": ["shiqianjuzhu", "sqjz"],
    "prehistoric-otter": ["shiqianshuita", "sqst"],
    "prehistoric-primate": ["shiqianlingzhanglei", "sqlzl"],
    "proboscis-monkey": ["changbihou", "cbh"],
    "pterosaur": ["yilong", "yl"],
    "pufferfish": ["hetun", "ht"],
    "pygmy-cormorant": ["zhuluchi", "zlc"],
    "python": ["mang", "m"],
    "quagga": ["banlv", "bl"],
    "quokka": ["duanweiaidaishu", "dwads"],
    "rabbit": ["tuzi", "tz"],
    "raccoon": ["huanxiong", "hx"],
    "raccoon-dog": ["hezi", "hz"],
    "rainbow-trout": ["hongzun", "hz"],
    "rattlesnake": ["xiangweishe", "xws"],
    "ray": ["yaoyu", "yy"],
    "red-headed-wood-pigeon": ["hongtoulinge", "htlg"],
    "red-panda": ["xiaoxiongmao", "xxm"],
    "red-wolf": ["redwolf", "hw"],
    "redback-spider": ["hongbeizhizhu", "hbzz"],
    "reed-parrotbill": ["zhendanyaque", "zdya"],
    "reindeer": ["xunlu", "xl"],
    "rhinoceros": ["xiniu", "xn"],
    "ribbon-winged-lacewing": ["sichicaoling", "scl"],
    "ribbon-worm": ["niuchong", "nc"],
    "rice-planthopper": ["daofeishi", "dfs"],
    "ring-tailed-lemur": ["huanweihuhou", "hwhh"],
    "roadrunner": ["zoujuan", "zj"],
    "robber-fly": ["daomeng", "dm"],
    "rocket-frog": ["huojianwa", "hjw"],
    "rooster": ["gongji", "gj"],
    "rose-tarantula": ["meiguibuniaozhu", "mgbnz"],
    "rove-beetle": ["yinchichong", "ycc"],
    "saber-toothed-tiger": ["jianchihu", "jch"],
    "saharan-silver-ant": ["sahalayinyi", "shlyy"],
    "saiga": ["gaobilingyang", "gbly"],
    "sailfish": ["qiyu", "qy"],
    "salamander": ["rongyuan", "ry"],
    "salmon": ["guiyu", "gy"],
    "sand-cat": ["shamao", "sm"],
    "sand-worm": ["shacan", "sc"],
    "sardine": ["shadingyu", "sdy"],
    "sawfish": ["juyao", "jy"],
    "scallop": ["shanbei", "sb"],
    "scaly-foot-snail": ["linzuluo", "lzl"],
    "schistosome": ["xuexichong", "xxc"],
    "scorpion": ["xiezi", "xz"],
    "sea-cucumber": ["haishen", "hs"],
    "sea-hare": ["haitu", "ht"],
    "sea-lion": ["haishi", "hs"],
    "sea-monkey": ["luchong", "lc"],
    "sea-otter": ["haita", "ht"],
    "sea-slug": ["haikuoyu", "hky"],
    "sea-snake": ["haishe", "hs"],
    "sea-turtle": ["haigui", "hg"],
    "seabird": ["hainiao", "hn"],
    "seagull": ["haiou", "ho"],
    "seahorse": ["haima", "hm"],
    "seal": ["haibao", "hb"],
    "serow": ["lieling", "ll"],
    "serpent-eagle": ["shediao", "sd"],
    "serrasalmid": ["shirenchang", "src"],
    "serrated-lizard": ["juchixi", "jcx"],
    "shar-pei": ["shapigou", "spg"],
    "shark": ["shayu", "sy"],
    "sharp-nosed-viper": ["jianbikui", "jbk"],
    "sheep": ["mianyang", "my"],
    "sheepdog": ["muyangquan", "myq"],
    "shell-creature": ["geli", "gl"],
    "shrike": ["bolao", "bl"],
    "shrimp": ["xia", "x"],
    "shy-bird": ["xiuqueniao", "xqn"],
    "sichuan-bush-warbler": ["sichuanshuying", "scsy"],
    "silkworm": ["can", "c"],
    "silver-carp": ["lianyu", "ly"],
    "silver-pheasant": ["baixian", "bx"],
    "skink": ["shilongzi", "slz"],
    "sloth": ["shulan", "sl"],
    "slow-loris": ["fenghou", "fh"],
    "slug": ["kuoyu", "ky"],
    "snail": ["woniu", "wn"],
    "snail-shell": ["luo", "l"],
    "snake": ["she", "s"],
    "snake-head-butterfly": ["shetoudie", "std"],
    "snake-head-caterpillar": ["shetouchong", "stc"],
    "snapping-turtle": ["egui", "eg"],
    "snow-leopard": ["xuebao", "xb"],
    "snow-monkey": ["ribenmihou", "rbmh"],
    "softshell-turtle": ["bie", "b"],
    "solenodon": ["gouchiqu", "gcq"],
    "songbird": ["mingqin", "mq"],
    "south-african-wildebeest": ["nanfeijiaoma", "nfjm"],
    "sparrow": ["maque", "mq"],
    "spectacled-bear": ["yanjingxiong", "yjx"],
    "sperm-whale": ["moxiangjing", "mxj"],
    "spider": ["zhizhu", "zz"],
    "spider-crab": ["zhizhuxie", "zzx"],
    "spiny-fish": ["ciqiyu", "cqy"],
    "spiny-lizard": ["cilizi", "clx"],
    "spiny-stink-bug": ["cicun", "cc"],
    "spiral-gill-worm": ["xuansaichong", "xsc"],
    "sponge": ["haimian", "hm"],
    "spotted-conch": ["bandianhailuo", "bdhl"],
    "spotted-tuatara": ["bandianxiechixi", "bdxcx"],
    "squid": ["youyu", "yy"],
    "squirrel": ["songshu", "ss"],
    "star-nosed-mole": ["xingbiyan", "xby"],
    "star-tortoise": ["xinggui", "xg"],
    "starfish": ["haixing", "hx"],
    "starling": ["liangniao", "ln"],
    "stick-insect": ["zhujiechong", "zjc"],
    "stingray": ["hongyu", "hy"],
    "stink-bug": ["chunxiang", "cx"],
    "stonefish": ["shitouyu", "sty"],
    "stream-frog": ["xiwa", "xw"],
    "striped-snake": ["tiaowenshe", "tws"],
    "striped-spider": ["tiaowenzhu", "twz"],
    "stygimoloch": ["minghelong", "mhl"],
    "suckerfish": ["yinyu", "yy"],
    "sunfish": ["taiyangyu", "tyy"],
    "surinam-toad": ["sulinanchan", "slnc"],
    "swallow": ["yanzi", "yz"],
    "swift": ["yuyan", "yy"],
    "tadpole": ["kedou", "kd"],
    "takin": ["lingniu", "ln"],
    "tapir": ["mo", "m"],
    "tardigrade": ["shuixiongchong", "sxc"],
    "tasmanian-devil": ["daiguan", "dg"],
    "termite": ["baiyi", "by"],
    "thylacine": ["dailang", "dl"],
    "tibetan-antelope": ["zangling", "zl"],
    "tibetan-macaque": ["zangqiuhou", "zqh"],
    "tibetan-mastiff": ["zangao", "za"],
    "tick": ["pichong", "pc"],
    "tiger": ["laohu", "lh"],
    "tiger-shrike": ["huwenbolao", "hwbl"],
    "tit": ["shanque", "sq"],
    "toad": ["chanchu", "cc"],
    "torrent-catfish": ["jiliunian", "jln"],
    "totoro": ["longmao", "lm"],
    "toxoplasma": ["gongxingchong", "gxc"],
    "transparent-fish": ["toumingyu", "tmy"],
    "tree-frog": ["shuwa", "sw"],
    "tree-lobster": ["shulongxia", "slx"],
    "trilobite": ["sanyechong", "syc"],
    "triops": ["houchong", "hc"],
    "triple-star-worm": ["sanxingchong", "sxc"],
    "tropical-conch": ["redaihailuo", "rdhl"],
    "tuna": ["jinqiangyu", "jqy"],
    "turkey": ["huaji", "hj"],
    "turtle": ["wugui", "wg"],
    "tusked-elephant": ["changyaxiang", "cyx"],
    "tylosaurus": ["haiwanglong", "hwl"],
    "tyrannosaurus": ["bawanglong", "bwl"],
    "urmia-gull": ["yiou", "yo"],
    "vampire-bat": ["xixuefu", "xxf"],
    "vaquita": ["xiaotoushuhaitun", "xtsht"],
    "velociraptor": ["lingdaolong", "ldl"],
    "vietnamese-mossy-frog": ["yuenantaiwa", "yntw"],
    "viper": ["kuishe", "ks"],
    "visayan-warty-pig": ["mishayanyouzhu", "msyyz"],
    "viscacha": ["shanrongshu", "srs"],
    "vole": ["tianshu", "ts"],
    "vulture": ["tujiu", "tj"],
    "walrus": ["haixiang", "hx"],
    "warthog": ["youzhu", "yz"],
    "wasp": ["huangfeng", "hf"],
    "water-buffalo": ["shuiniu", "sn"],
    "water-spider": ["shuizhizhu", "szz"],
    "wattled-crow": ["rouchuiya", "rcy"],
    "weasel": ["huangyou", "hy"],
    "whale": ["jingyu", "jy"],
    "whale-shark": ["jingsha", "js"],
    "white-breasted-waterhen": ["baixiongkueniao", "bxken"],
    "white-footed-mouse": ["baizushu", "bzs"],
    "white-rumped-munia": ["baiyaowenniao", "bywn"],
    "wild-boar": ["yezhu", "yz"],
    "wildcat": ["yemao", "ym"],
    "winged-raptor": ["youyimengqin", "yymq"],
    "wolf": ["lang", "l"],
    "wolfdog": ["langgou", "lg"],
    "wood-cockroach": ["mulian", "ml"],
    "wood-pigeon": ["linge", "lg"],
    "woodpecker": ["zhuomuniao", "zmn"],
    "worm": ["ruanchong", "rc"],
    "yak": ["maoniu", "mn"],
    "yangtze-alligator": ["yangzie", "yze"],
    "yangtze-giant-softshell": ["banbie", "bb"],
    "yellow-bellied-water-snake": ["huangfushuishe", "hfss"],
    "yellow-breasted-bunting": ["huangxiongwu", "hxw"],
    "yellow-croaker": ["huangguyu", "hgy"],
    "yeti-crab": ["xuerenxie", "xrx"],
    "zebra": ["banma", "bm"],
    "zebra-finch": ["banxiongcaoque", "bxcq"],
    "zebrafish": ["banmayu", "bmy"],
    "zorapteran": ["quechichong", "qcc"],
}

# BEGIN ALIAS_PINYIN（由 scripts/build-pinyin.py 生成，请勿手改）
ALIAS_PINYIN = {
    "一角鲸": ["yijiaojing", "yjj"],
    "七星鳗": ["qixingman", "qxm"],
    "三文鱼": ["sanwenyu", "swy"],
    "三眼恐龙虾": ["sanyankonglongxia", "syklx"],
    "中国龙": ["zhongguolong", "zgl"],
    "丰年虾": ["fengnianxia", "fnx"],
    "丽鱼": ["liyu", "ly"],
    "乌桕大蚕蛾": ["wujiudacane", "wjdce"],
    "亚洲野犬": ["yazhouyequan", "yzyq"],
    "人面天蛾": ["renmiantiane", "rmte"],
    "仰鼻猴": ["yangbihou", "ybh"],
    "兔": ["tu", "t"],
    "八爪鱼": ["bazhaoyu", "bzy"],
    "六角恐龙": ["liujiaokonglong", "ljkl"],
    "冈比亚袋鼠": ["gangbiyadaishu", "gbyds"],
    "冠尾鸟": ["guanweiniao", "gwn"],
    "加拿大黑雁": ["jianadaheiyan", "jndhy"],
    "加湾鼠海豚": ["jiawanshuhaitun", "jwsht"],
    "北美狼": ["beimeilang", "bml"],
    "吞拿鱼": ["tunnayu", "tny"],
    "吸盘鱼": ["xipanyu", "xpy"],
    "吸盘鲨": ["xipansha", "xps"],
    "吻鱼": ["wenyu", "wy"],
    "咖啡果甲虫": ["kafeiguojiachong", "kfgjc"],
    "哔哔鸟": ["bibiniao", "bbn"],
    "喷水鱼": ["penshuiyu", "psy"],
    "四脚蛇": ["sijiaoshe", "sjs"],
    "圆鳍鱼": ["yuanqiyu", "yqy"],
    "土狼": ["tulang", "tl"],
    "地龙": ["dilong", "dl"],
    "基瓦蟹": ["jiwaxie", "jwx"],
    "塔斯马尼亚恶魔": ["tasimaniyaemo", "tsmnyem"],
    "塘螺": ["tangluo", "tl"],
    "夜猫子": ["yemaozi", "ymz"],
    "大熊猫": ["daxiongmao", "dxm"],
    "大闸蟹": ["dazhaxie", "dzx"],
    "大黄蜂": ["dahuangfeng", "dhf"],
    "天堂鸟": ["tiantangniao", "ttn"],
    "娃娃鱼": ["wawayu", "wwy"],
    "婆罗洲犀牛": ["poluozhouxiniu", "plzxn"],
    "安第斯蟾蜍": ["andisichanchu", "adscc"],
    "家雀": ["jiaqiao", "jq"],
    "小仓鼠": ["xiaocangshu", "xcs"],
    "小企鹅": ["xiaoqie", "xqe"],
    "小兔": ["xiaotu", "xt"],
    "小强": ["xiaoqiang", "xq"],
    "小松鼠": ["xiaosongshu", "xss"],
    "小海豚": ["xiaohaitun", "xht"],
    "小熊": ["xiaoxiong", "xx"],
    "小狐狸": ["xiaohuli", "xhl"],
    "小狗": ["xiaogou", "xg"],
    "小猪": ["xiaozhu", "xz"],
    "小猫": ["xiaomao", "xm"],
    "小羊": ["xiaoyang", "xy"],
    "小老鼠": ["xiaolaoshu", "xls"],
    "小苍蝇": ["xiaocangying", "xcy"],
    "小虾": ["xiaoxia", "xx"],
    "小蚂蚁": ["xiaomayi", "xmy"],
    "小蚊子": ["xiaowenzi", "xwz"],
    "小蛇": ["xiaoshe", "xs"],
    "小蜗牛": ["xiaowoniu", "xwn"],
    "小蜘蛛": ["xiaozhizhu", "xzz"],
    "小蜜蜂": ["xiaomifeng", "xmf"],
    "小蝙蝠": ["xiaobianfu", "xbf"],
    "小袋鼠": ["xiaodaishu", "xds"],
    "小香猪": ["xiaoxiangzhu", "xxz"],
    "小鳄龟": ["xiaoegui", "xeg"],
    "小鸡": ["xiaoji", "xj"],
    "小鸬鹚": ["xiaoluci", "xlc"],
    "岩蟒": ["yanmang", "ym"],
    "崖燕": ["yayan", "yy"],
    "巨鼠": ["jushu", "js"],
    "布谷鸟": ["buguniao", "bgn"],
    "平头哥": ["pingtouge", "ptg"],
    "平鱼": ["pingyu", "py"],
    "床虱": ["chuangshi", "cs"],
    "弓形体": ["gongxingti", "gxt"],
    "强棱蜥": ["qianglengxi", "qlx"],
    "扁形动物": ["bianxingdongwu", "bxdw"],
    "托托罗": ["tuotuoluo", "ttl"],
    "扬子鳖": ["yangzibie", "yzb"],
    "扭角羚": ["niujiaoling", "njl"],
    "拟斑马": ["nibanma", "nbm"],
    "斑马雀": ["banmaque", "bmq"],
    "旱獭": ["hanta", "ht"],
    "明虾": ["mingxia", "mx"],
    "星鼻鼹鼠": ["xingbiyanshu", "xbys"],
    "暴龙": ["baolong", "bl"],
    "木蚁": ["muyi", "my"],
    "朱鹭": ["zhulu", "zl"],
    "杀人鲸": ["sharenjing", "srj"],
    "枯叶蛱蝶": ["kuyejiadie", "kyjd"],
    "树獭": ["shuta", "st"],
    "树皮蜘蛛": ["shupizhizhu", "spzz"],
    "树袋熊": ["shudaixiong", "sdx"],
    "栗鼠": ["lishu", "ls"],
    "桂花蝉": ["guihuachan", "ghc"],
    "桂花鱼": ["guihuayu", "ghy"],
    "桡足类": ["raozulei", "rzl"],
    "械齿鲸": ["xiechijing", "xcj"],
    "母鸡": ["muji", "mj"],
    "毒鲉": ["duyou", "dy"],
    "毛虫": ["maochong", "mc"],
    "毛驴": ["maolv", "ml"],
    "水虎鱼": ["shuihuyu", "shy"],
    "水蛛": ["shuizhu", "sz"],
    "江猪": ["jiangzhu", "jz"],
    "沙皮": ["shapi", "sp"],
    "沙虫": ["shachong", "sc"],
    "河狸鼠": ["helishu", "hls"],
    "河鲀": ["hetun", "ht"],
    "泰国斗鱼": ["taiguodouyu", "tgdy"],
    "海兔": ["haitu", "ht"],
    "海狸": ["haili", "hl"],
    "海猴子": ["haihouzi", "hhz"],
    "海獭": ["haita", "ht"],
    "海葵鱼": ["haikuiyu", "hky"],
    "海蜇": ["haizhe", "hz"],
    "海蝎": ["haixie", "hx"],
    "海螺": ["hailuo", "hl"],
    "海龟": ["haigui", "hg"],
    "淡菜": ["dancai", "dc"],
    "清道夫鱼": ["qingdaofuyu", "qdfy"],
    "漏斗蛛": ["loudouzhu", "ldz"],
    "火鸟": ["huoniao", "hn"],
    "熊": ["xiong", "x"],
    "燕鱼": ["yanyu", "yy"],
    "犬": ["quan", "q"],
    "狗鱼鲷": ["gouyudiao", "gyd"],
    "狮": ["shi", "s"],
    "狮虎": ["shihu", "sh"],
    "狼": ["lang", "l"],
    "狼犬": ["langquan", "lq"],
    "猩猩": ["xingxing", "xx"],
    "猫咪": ["maomi", "mm"],
    "猫熊": ["maoxiong", "mx"],
    "猫猴": ["maohou", "mh"],
    "猴": ["hou", "h"],
    "獭": ["ta", "t"],
    "瓢虫茧蜂": ["piaochongjianfeng", "pcjf"],
    "生蚝": ["shenghao", "sh"],
    "田凫": ["tianfu", "tf"],
    "田螺": ["tianluo", "tl"],
    "田鸡": ["tianji", "tj"],
    "甲鱼": ["jiayu", "jy"],
    "疱蟾": ["paochan", "pc"],
    "癞蛤蟆": ["laihama", "lhm"],
    "白熊": ["baixiong", "bx"],
    "白鲢": ["bailian", "bl"],
    "白鳍豚": ["baiqitun", "bqt"],
    "白鸽": ["baige", "bg"],
    "白鼻狸": ["baibili", "bbl"],
    "百足虫": ["baizuchong", "bzc"],
    "皮皮虾": ["pipixia", "ppx"],
    "知了": ["zhiliao", "zl"],
    "砗磲": ["chequ", "cq"],
    "神话之鸟": ["shenhuazhiniao", "shzn"],
    "禾雀": ["heque", "hq"],
    "科莫多龙": ["kemoduolong", "kmdl"],
    "管鼻鹱": ["guanbihu", "gbh"],
    "类人猿": ["leirenyuan", "lry"],
    "红太狼": ["hongtailang", "htl"],
    "红熊猫": ["hongxiongmao", "hxm"],
    "红狗": ["honggou", "hg"],
    "红背蛛": ["hongbeizhu", "hbz"],
    "红腹锦鸡": ["hongfujinji", "hfjj"],
    "线虫": ["xianchong", "xc"],
    "绢毛猴": ["juanmaohou", "jmh"],
    "绿海龟": ["lvhaigui", "lhg"],
    "缓步动物": ["huanbudongwu", "hbdw"],
    "羊": ["yang", "y"],
    "美凤蝶": ["meifengdie", "mfd"],
    "美西螈": ["meixiyuan", "mxy"],
    "翼猛禽": ["yimengqin", "ymq"],
    "老鸹": ["laogua", "lg"],
    "肉垂乌鸦": ["rouchuiwuya", "rcwy"],
    "胖头鱼": ["pangtouyu", "pty"],
    "脂鲤": ["zhili", "zl"],
    "腻虫": ["nichong", "nc"],
    "臭大姐": ["choudajie", "cdj"],
    "花尾榛鸡": ["huaweizhenji", "hwzj"],
    "花蛤": ["huaha", "hh"],
    "花鸟": ["huaniao", "hn"],
    "苏里南负子蟾": ["sulinanfuzichan", "slnfzc"],
    "苔蛙": ["taiwa", "tw"],
    "菲律宾疣猪": ["feilvbinyouzhu", "flbyz"],
    "蓑鲉": ["suoyou", "sy"],
    "蓝角马": ["lanjiaoma", "ljm"],
    "藏猕猴": ["cangmihou", "cmh"],
    "藏羚羊": ["canglingyang", "cly"],
    "虎": ["hu", "h"],
    "虫草": ["chongcao", "cc"],
    "蚂蚱": ["mazha", "mz"],
    "蚂蟥": ["mahuang", "mh"],
    "蚕宝宝": ["canbaobao", "cbb"],
    "蛇头蛾": ["shetoue", "ste"],
    "蛐蛐": ["ququ", "qq"],
    "蛙": ["wa", "w"],
    "蜂鸟蛾": ["fengniaoe", "fne"],
    "蜱": ["pi", "p"],
    "蝇": ["ying", "y"],
    "蝶": ["die", "d"],
    "蟒蛇": ["mangshe", "ms"],
    "蟹": ["xie", "x"],
    "豆豆龙": ["doudoulong", "ddl"],
    "象": ["xiang", "x"],
    "豺狼": ["chailang", "cl"],
    "貉子": ["haozi", "hz"],
    "贝壳": ["beike", "bk"],
    "负子蟾": ["fuzichan", "fzc"],
    "赛加羚羊": ["saijialingyang", "sjly"],
    "跳跳鱼": ["tiaotiaoyu", "tty"],
    "迅猛龙": ["xunmenglong", "xml"],
    "野田鼠": ["yetianshu", "yts"],
    "金丝猴": ["jinsihou", "jsh"],
    "金仰鼻猴": ["jinyangbihou", "jybh"],
    "金狼": ["jinlang", "jl"],
    "金色树蛇": ["jinseshushe", "jsss"],
    "金龙鱼": ["jinlongyu", "jly"],
    "钓鱼猫": ["diaoyumao", "dym"],
    "银鸡": ["yinji", "yj"],
    "锤头鲨": ["chuitousha", "cts"],
    "锦鲤龙": ["jinlilong", "jll"],
    "锯腹脂鲤": ["jufuzhili", "jfzl"],
    "长棘海星": ["zhangjihaixing", "zjhx"],
    "长毛兔": ["changmaotu", "cmt"],
    "长毛象": ["changmaoxiang", "cmx"],
    "长耳猫头鹰": ["zhangermaotouying", "zemty"],
    "长脚盲蛛": ["zhangjiaomangzhu", "zjmz"],
    "长鼻猿": ["zhangbiyuan", "zby"],
    "阿拉斯加帝王蟹": ["alasijiadiwangxie", "alsjdwx"],
    "隼": ["sun", "s"],
    "雀鳝": ["queshan", "qs"],
    "雄鸡": ["xiongji", "xj"],
    "雪猴": ["xuehou", "xh"],
    "霸王龙": ["bawanglong", "bwl"],
    "非洲大蜗牛": ["feizhoudawoniu", "fzdwn"],
    "非洲猎犬": ["feizhouliequan", "fzlq"],
    "面包虫": ["mianbaochong", "mbc"],
    "飞蛾": ["feie", "fe"],
    "食尸甲": ["shishijia", "ssj"],
    "马蜂": ["mafeng", "mf"],
    "马蹄蟹": ["matixie", "mtx"],
    "骏马": ["junma", "jm"],
    "鬼狒": ["guifei", "gf"],
    "魔王蛙": ["mowangwa", "mww"],
    "魔鬼鱼": ["moguiyu", "mgy"],
    "鱼狗": ["yugou", "yg"],
    "鲟鱼": ["xunyu", "xy"],
    "鲤": ["li", "l"],
    "鲨": ["sha", "s"],
    "鲮鲤": ["lingli", "ll"],
    "鲸": ["jing", "j"],
    "鳄": ["e", "e"],
    "鳄鱼卡通": ["eyukatong", "eykt"],
    "鳄鱼龟": ["eyugui", "eyg"],
    "鸦雀": ["yaque", "yq"],
    "鸭": ["ya", "y"],
    "鸮面鹦鹉": ["xiaomianyingwu", "xmyw"],
    "鹦哥": ["yingge", "yg"],
    "鹩莺": ["liaoying", "ly"],
    "鹿": ["lu", "l"],
    "黄牛": ["huangniu", "hn"],
    "黄貂鱼": ["huangdiaoyu", "hdy"],
    "黄鼠狼": ["huangshulang", "hsl"],
    "黑寡妇": ["heiguafu", "hgf"],
    "黑脉金斑蝶": ["heimaijinbandie", "hmjbd"],
    "黑金丝猴": ["heijinsihou", "hjsh"],
    "鼍": ["tuo", "t"],
    "鼠": ["shu", "s"],
    "鼬科": ["youke", "yk"],
    "鼻涕虫": ["bitichong", "btc"],
    "齿蛉": ["chiling", "cl"],
    "龙": ["long", "l"],
    "龟": ["gui", "g"],
}
# END ALIAS_PINYIN

# 替代拼写：pypinyin 只给一种读法，ü 与多音字另有常见写法，手工补充。
# 值会并进该别名的拼音列表，匹配规则与主拼写相同（前缀匹配）。
ALIAS_EXTRA = {
    "绿海龟": ["luhaigui"],
    "家雀": ["jiaque"],
}

# 页面图标：优先用 cat-01，缺失时退回任意一个图标。
FAVICON = "icons/cat/cat-01.svg"

TEMPLATE = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>动物图标库 · __COUNT__ 个图标</title>
<link rel="icon" href="__FAVICON__" type="image/svg+xml">
<style>
  :root {
    --bg: #f7f7f5;
    --surface: #ffffff;
    --line: #e4e4df;
    --ink: #1a1a18;
    --muted: #8a8a84;
    --accent: #2f6f4e;
    --accent-soft: #eaf2ed;
    --radius: 10px;
    --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; }
  body {
    background: var(--bg);
    color: var(--ink);
    font: 14px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
          "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    -webkit-font-smoothing: antialiased;
  }

  header {
    position: sticky; top: 0; z-index: 20;
    display: flex; align-items: center; gap: 16px;
    padding: 14px 24px;
    background: rgba(247, 247, 245, .88);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--line);
  }
  header h1 { margin: 0; font-size: 15px; font-weight: 600; letter-spacing: .01em; }
  header .stat { color: var(--muted); font-size: 13px; font-variant-numeric: tabular-nums; }
  header .spacer { flex: 1; }

  .search { position: relative; }
  .search input {
    width: 240px; padding: 7px 12px 7px 30px;
    border: 1px solid var(--line); border-radius: 8px;
    background: var(--surface); color: var(--ink);
    font: inherit; font-size: 13px;
    outline: none; transition: border-color .15s, box-shadow .15s;
  }
  .search input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
  .search svg { position: absolute; left: 10px; top: 50%; transform: translateY(-50%); width: 13px; height: 13px; stroke: var(--muted); fill: none; stroke-width: 2; }

  .layout { display: flex; align-items: flex-start; gap: 24px; padding: 24px; max-width: 1500px; margin: 0 auto; }
  main { flex: 1; min-width: 0; }

  /* 多列瀑布流：卡片高度各自独立，不会为了对齐行高被拉长或留白 */
  .grid { column-width: 310px; column-gap: 16px; }
  .card { break-inside: avoid; page-break-inside: avoid; margin: 0 0 16px; }

  .card {
    background: var(--surface); border: 1px solid var(--line);
    border-radius: var(--radius); padding: 12px 12px 10px;
  }
  .card-head { display: flex; align-items: baseline; gap: 8px; margin: 0 2px 10px; }
  .card-head .zh { font-size: 13px; font-weight: 600; letter-spacing: .02em; }
  .card-head .name { font-family: var(--mono); font-size: 12px; color: var(--muted); letter-spacing: .02em; }
  .card-head .count { margin-left: auto; color: var(--muted); font-size: 11.5px; font-variant-numeric: tabular-nums; }

  .variants { display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; }

  .tile {
    position: relative; display: block; width: 100%; aspect-ratio: 1;
    padding: 6px; border: 1px solid transparent; border-radius: 8px;
    background: #fbfbfa; cursor: pointer; transition: background .12s, border-color .12s, transform .12s;
  }
  .tile:hover { background: var(--accent-soft); transform: translateY(-1px); }
  .tile img { width: 100%; height: 100%; object-fit: contain; display: block; }
  .tile .tag {
    position: absolute; left: 5px; bottom: 3px;
    font-family: var(--mono); font-size: 9.5px; color: var(--muted);
    opacity: 0; transition: opacity .12s;
  }
  .tile:hover .tag, .tile.selected .tag { opacity: 1; }
  .tile.selected { border-color: var(--accent); background: var(--accent-soft); }
  .tile.selected::after {
    content: ""; position: absolute; right: 4px; top: 4px;
    width: 7px; height: 7px; border-radius: 50%; background: var(--accent);
  }

  aside {
    position: sticky; top: 76px; width: 320px; flex: none;
    background: var(--surface); border: 1px solid var(--line);
    border-radius: var(--radius); padding: 16px;
  }
  aside.empty { color: var(--muted); font-size: 13px; text-align: center; padding: 48px 16px; }
  .preview {
    display: flex; align-items: center; justify-content: center;
    height: 180px; background: #fbfbfa; border-radius: 8px; margin-bottom: 14px;
  }
  .preview img { max-width: 150px; max-height: 150px; }
  .meta { font-family: var(--mono); font-size: 12px; line-height: 1.9; word-break: break-all; }
  .meta .k { color: var(--muted); }
  .actions { display: flex; gap: 8px; margin-top: 14px; }
  button {
    font: inherit; font-size: 12.5px; padding: 7px 12px; border-radius: 7px;
    border: 1px solid var(--line); background: var(--surface); color: var(--ink);
    cursor: pointer; transition: background .12s, border-color .12s;
  }
  button:hover { background: #f2f2ef; }
  button.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
  button.primary:hover { background: #275c41; }
  button.wide { flex: 1; }

  .selbar {
    position: fixed; left: 50%; bottom: 20px; transform: translateX(-50%);
    display: flex; align-items: center; gap: 12px;
    padding: 9px 12px 9px 16px;
    background: var(--ink); color: #fff; border-radius: 999px;
    box-shadow: 0 6px 24px rgba(0,0,0,.18); font-size: 13px;
    opacity: 0; pointer-events: none; transition: opacity .15s, transform .15s;
  }
  .selbar.show { opacity: 1; pointer-events: auto; transform: translateX(-50%) translateY(0); }
  .selbar { flex-wrap: wrap; justify-content: center; max-width: calc(100vw - 40px); }
  .pager button.ghost { margin-left: 10px; }
  .selbar .n { font-variant-numeric: tabular-nums; }
  .selbar button { background: transparent; border-color: rgba(255,255,255,.28); color: #fff; padding: 5px 11px; }
  .selbar button:hover { background: rgba(255,255,255,.12); }

  .toast {
    position: fixed; left: 50%; bottom: 84px; transform: translateX(-50%) translateY(6px);
    background: var(--accent); color: #fff; font-size: 12.5px;
    padding: 7px 14px; border-radius: 999px; opacity: 0;
    transition: opacity .18s, transform .18s; pointer-events: none; z-index: 40;
  }
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }

  .pager {
    display: flex; align-items: center; justify-content: center; gap: 6px;
    padding: 4px 0 56px; flex-wrap: wrap;
  }
  .pager button { min-width: 34px; padding: 6px 9px; font-variant-numeric: tabular-nums; }
  .pager button.active { background: var(--accent); border-color: var(--accent); color: #fff; }
  .pager button:disabled { opacity: .35; cursor: default; }
  .pager button:disabled:hover { background: var(--surface); }
  .pager .info { color: var(--muted); font-size: 12.5px; margin-left: 8px; }

  .side-sec { margin-top: 13px; }
  .side-label {
    font-size: 10.5px; color: var(--muted); margin-bottom: 6px;
    letter-spacing: .04em; text-transform: uppercase;
  }
  .chips { display: flex; gap: 7px; flex-wrap: wrap; align-items: center; }
  .chip {
    width: 21px; height: 21px; border-radius: 50%; padding: 0; flex: none;
    border: 1px solid var(--line); cursor: pointer; background: #fff;
  }
  .chip.on { box-shadow: 0 0 0 2px var(--surface), 0 0 0 3.5px var(--accent); }
  input.chip { -webkit-appearance: none; appearance: none; overflow: hidden; }
  input.chip::-webkit-color-swatch-wrapper { padding: 0; }
  input.chip::-webkit-color-swatch { border: none; }
  .pill {
    font-size: 11.5px; padding: 3px 9px; border-radius: 999px;
    border: 1px solid var(--line); background: var(--surface); cursor: pointer;
  }
  .pill.on { background: var(--accent); border-color: var(--accent); color: #fff; }
  .preview.dark { background: #17170f; }
  .preview.checker {
    background-image:
      linear-gradient(45deg, #e8e8e2 25%, transparent 25%),
      linear-gradient(-45deg, #e8e8e2 25%, transparent 25%),
      linear-gradient(45deg, transparent 75%, #e8e8e2 75%),
      linear-gradient(-45deg, transparent 75%, #e8e8e2 75%);
    background-size: 14px 14px;
    background-position: 0 0, 0 7px, 7px -7px, -7px 0;
  }
  .glyph { flex: none; }
  .glyph img { width: 100%; height: 100%; display: block; }
  .ladder { display: flex; align-items: flex-end; gap: 13px; padding: 4px 0 0; }
  .ladder figure { margin: 0; text-align: center; }
  .ladder img { display: block; margin: 0 auto 3px; }
  .ladder figcaption { font-size: 9.5px; color: var(--muted); font-family: var(--mono); }
  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }
  .grid2 button { font-size: 12px; padding: 6px 6px; }
  .pngrow { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; }
  .pngrow button { font-size: 11.5px; padding: 5px 0; }
  .hint { font-size: 10.5px; color: var(--muted); line-height: 1.65; margin-top: 7px; }

  .hidden { display: none !important; }

  @media (max-width: 900px) {
    .layout { flex-direction: column; padding: 16px; }
    aside { position: static; width: 100%; }
    header { flex-wrap: wrap; padding: 12px 16px; }
    .search input { width: 160px; }
  }
</style>
</head>
<body>

<header>
  <h1>动物图标库</h1>
  <span class="stat" id="stat"></span>
  <span class="spacer"></span>
  <div class="search">
    <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
    <input id="q" type="search" placeholder="搜索动物名，支持中文与拼音" autocomplete="off">
  </div>
</header>

<div class="layout">
  <main>
    <div class="grid" id="grid"></div>
    <nav class="pager" id="pager">
      <button id="prev" type="button">上一页</button>
      <span id="pages" style="display:contents"></span>
      <button id="next" type="button">下一页</button>
      <button id="selectpage" type="button" class="ghost">全选本页</button>
      <span class="info" id="pageinfo"></span>
    </nav>
  </main>
  <aside class="empty" id="aside">点击任意图标查看详情</aside>
</div>

<div class="selbar" id="selbar">
  <span>已选 <span class="n" id="selcount">0</span> 个</span>
  <button id="copyall">复制全部路径</button>
  <button id="zipall">下载 ZIP</button>
  <button id="csvall">清单 CSV</button>
  <button id="jsonall">清单 JSON</button>
  <button id="clearall">清空</button>
</div>

<div class="toast" id="toast"></div>

<script>
const DATA = __DATA__;

const grid = document.getElementById('grid');
const stat = document.getElementById('stat');
const aside = document.getElementById('aside');
const selbar = document.getElementById('selbar');
const selcount = document.getElementById('selcount');
const toastEl = document.getElementById('toast');

const selected = new Set();
let current = null;

const total = DATA.reduce((n, a) => n + a.variants.length, 0);
stat.textContent = DATA.length + ' 种动物 · ' + total + ' 个图标';

function el(tag, cls, html) {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  if (html != null) node.innerHTML = html;
  return node;
}

for (const animal of DATA) {
  const card = el('div', 'card');
  const head = el('div', 'card-head');
  head.appendChild(el('span', 'zh', animal.zh));
  head.appendChild(el('span', 'name', animal.name));
  head.appendChild(el('span', 'count', animal.variants.length + ' 变体'));
  card.appendChild(head);

  const wrap = el('div', 'variants');
  for (const v of animal.variants) {
    const tile = el('button', 'tile');
    tile.type = 'button';
    tile.dataset.path = v.path;
    tile.title = v.path;

    const img = document.createElement('img');
    img.src = v.path;
    img.alt = v.name;
    img.loading = 'lazy';
    tile.appendChild(img);
    tile.appendChild(el('span', 'tag', v.index));

    tile.addEventListener('click', () => pick(v, tile));
    wrap.appendChild(tile);
  }
  card.appendChild(wrap);
  card.dataset.search = [animal.name, animal.zh, ...(animal.aliases || [])]
    .join(' ')
    .toLowerCase();
  card.dataset.pinyin = (animal.pinyin || []).join(' ');
  grid.appendChild(card);
}

function pick(v, tile) {
  current = v;
  if (selected.has(v.path)) {
    selected.delete(v.path);
    tile.classList.remove('selected');
  } else {
    selected.add(v.path);
    tile.classList.add('selected');
  }
  renderAside(v);
  renderSelbar();
}

/* ---------- 单品操作：下载 / 源码 / 着色 / 尺寸 / 导出 ---------- */

const TONES = [
  { id: 'black', color: '#111111', label: '黑' },
  { id: 'white', color: '#ffffff', label: '白' },
  { id: 'accent', color: '#2f6f4e', label: '主题绿' }
];
const SURFACES = [
  { id: 'light', label: '浅底' },
  { id: 'dark', label: '深底' },
  { id: 'checker', label: '透明格' }
];
const PNG_SIZES = [64, 128, 256, 512];

const remote = location.protocol !== 'file:';
const svgCache = new Map();
let toneId = 'black';
let toneColor = TONES[0].color;
let surfaceId = 'light';

function toneValue() {
  const hit = TONES.find((t) => t.id === toneId);
  return hit ? hit.color : toneColor;
}

function maskDecl(path, color) {
  const u = 'url("' + path + '") center / contain no-repeat';
  return 'background:' + color + ';-webkit-mask:' + u + ';mask:' + u + ';';
}

function glyph(v, size) {
  const box = document.createElement('div');
  box.className = 'glyph';
  box.style.width = size + 'px';
  box.style.height = size + 'px';
  if (remote) {
    box.style.cssText += maskDecl(v.path, toneValue());
  } else {
    // 本地打开时 mask 不会加载，退化为原图 + 反色
    const img = document.createElement('img');
    img.src = v.path;
    img.alt = v.name;
    if (toneId === 'white') img.style.filter = 'invert(1)';
    box.appendChild(img);
  }
  return box;
}

function basename(p) {
  const f = p.split('/').pop();
  return f.endsWith('.svg') ? f.slice(0, -4) : f;
}

function triggerDownload(url, name) {
  const a = document.createElement('a');
  a.href = url;
  a.download = name;
  a.rel = 'noopener';
  document.body.appendChild(a);
  a.click();
  a.remove();
}

function downloadSvg(v) {
  triggerDownload(v.path, basename(v.path) + '.svg');
  toast('已下载 ' + basename(v.path) + '.svg');
}

async function loadSvg(v) {
  if (svgCache.has(v.path)) return svgCache.get(v.path);
  const res = await fetch(v.path);
  if (!res.ok) throw new Error('HTTP ' + res.status);
  const text = await res.text();
  svgCache.set(v.path, text);
  return text;
}

function needRemote(why) {
  if (remote) return true;
  toast(why);
  return false;
}

async function copySource(v) {
  if (!needRemote('本地双击打开无法读取源码，请用线上站点')) return;
  try {
    const text = await loadSvg(v);
    await copy(text, '已复制 SVG 源码（' + text.length + ' 字符）');
  } catch (e) {
    toast('读取失败：' + e.message);
  }
}

async function copyDataUri(v) {
  if (!needRemote('本地双击打开无法生成 data URI，请用线上站点')) return;
  try {
    const uri = 'data:image/svg+xml,' + encodeURIComponent(await loadSvg(v));
    await copy(uri, '已复制 data URI（' + (uri.length / 1024).toFixed(1) + ' KB）');
  } catch (e) {
    toast('读取失败：' + e.message);
  }
}

function maskSnippet(v) {
  const u = 'url(' + v.path + ') center / contain no-repeat';
  return `.icon {
  display: inline-block;
  width: 1em;
  height: 1em;
  background: currentColor;
  -webkit-mask: ${u};
  mask: ${u};
}`;
}

function copyMask(v) {
  copy(maskSnippet(v), '已复制 mask 片段');
}

function componentName(v) {
  return 'Icon' + basename(v.path).split('-')
    .filter(Boolean)
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join('');
}

function spriteRef(v) {
  const dir = v.path.split('/')[1];
  return 'dist/sprites/' + dir + '.svg#' + basename(v.path);
}

function useSnippet(v) {
  return '<svg class="icon" aria-hidden="true"><use href="' + spriteRef(v) + '"/></svg>';
}

// 当前动物的全部变体，用来一次性复制整组
function groupVariants(v) {
  const dir = v.path.split('/')[1];
  const animal = DATA.filter((a) => a.variants.some((x) => x.path.split('/')[1] === dir))[0];
  return animal ? animal.variants : [v];
}

function groupSnippet(v) {
  return groupVariants(v).map(useSnippet).join(String.fromCharCode(10));
}

function reactSnippet(v) {
  const u = 'url(/' + v.path + ') center / contain no-repeat';
  return `export function ${componentName(v)}({ size = 24, className = "", ...rest }) {
  return (
    <span
      {...rest}
      className={className}
      style={{
        display: "inline-block",
        width: size,
        height: size,
        backgroundColor: "currentColor",
        WebkitMask: "${u}",
        mask: "${u}",
      }}
    />
  );
}`;
}

function vueSnippet(v) {
  const u = 'url(/' + v.path + ') center / contain no-repeat';
  const endTag = '</' + 'script>';
  return `<template>
  <span class="icon" :style="{ width: size + 'px', height: size + 'px' }" />
</template>

<script setup>
defineProps({ size: { type: Number, default: 24 } });
${endTag}

<style scoped>
.icon {
  display: inline-block;
  background: currentColor;
  -webkit-mask: ${u};
  mask: ${u};
}
</style>`;
}

async function exportPng(v, size) {
  try {
    const img = new Image();
    img.src = v.path;
    await img.decode();
    const canvas = document.createElement('canvas');
    canvas.width = size;
    canvas.height = size;
    const ctx = canvas.getContext('2d');
    // SVG 有 viewBox 且默认 preserveAspectRatio=meet，画进方框会等比留白，不拉伸
    ctx.drawImage(img, 0, 0, size, size);
    const blob = await new Promise((res, rej) => {
      canvas.toBlob((b) => (b ? res(b) : rej(new Error('canvas 为空'))), 'image/png');
    });
    const url = URL.createObjectURL(blob);
    triggerDownload(url, basename(v.path) + '@' + size + '.png');
    setTimeout(() => URL.revokeObjectURL(url), 6000);
    toast('已导出 ' + size + '×' + size + ' PNG');
  } catch (e) {
    toast(remote ? '导出失败：' + e.message : '本地双击打开无法导出 PNG，请用线上站点');
  }
}

function renderAside(v) {
  aside.className = '';
  aside.innerHTML = '';

  const preview = el('div', 'preview' + (surfaceId === 'dark' ? ' dark' : surfaceId === 'checker' ? ' checker' : ''));
  preview.appendChild(glyph(v, 132));
  aside.appendChild(preview);

  const secColor = el('div', 'side-sec');
  secColor.appendChild(el('div', 'side-label', '前景色'));
  const chips = el('div', 'chips');
  for (const t of TONES) {
    const b = el('button', 'chip' + (t.id === toneId ? ' on' : ''));
    b.type = 'button';
    b.style.background = t.color;
    const disabled = !remote && t.id !== 'black' && t.id !== 'white';
    b.disabled = disabled;
    b.title = disabled ? t.label + '（本地打开不可用）' : t.label;
    b.addEventListener('click', () => {
      toneId = t.id;
      toneColor = t.color;
      renderAside(v);
    });
    chips.appendChild(b);
  }
  const custom = el('input', 'chip' + (toneId === 'custom' ? ' on' : ''));
  custom.type = 'color';
  custom.value = toneId === 'custom' ? toneColor : '#7a7a72';
  custom.title = remote ? '自定义颜色' : '自定义颜色（本地打开不可用）';
  custom.disabled = !remote;
  custom.addEventListener('input', () => {
    toneId = 'custom';
    toneColor = custom.value;
    renderAside(v);
  });
  chips.appendChild(custom);
  secColor.appendChild(chips);

  const surfaces = el('div', 'chips');
  surfaces.style.marginTop = '7px';
  for (const s of SURFACES) {
    const b = el('button', 'pill' + (s.id === surfaceId ? ' on' : ''));
    b.type = 'button';
    b.textContent = s.label;
    b.addEventListener('click', () => {
      surfaceId = s.id;
      renderAside(v);
    });
    surfaces.appendChild(b);
  }
  secColor.appendChild(surfaces);
  aside.appendChild(secColor);

  const secSize = el('div', 'side-sec');
  secSize.appendChild(el('div', 'side-label', '尺寸预览'));
  const ladder = el('div', 'ladder');
  for (const s of [16, 24, 32, 48, 64]) {
    const fig = document.createElement('figure');
    const im = document.createElement('img');
    im.src = v.path;
    im.alt = v.name;
    im.width = s;
    im.height = s;
    const cap = document.createElement('figcaption');
    cap.textContent = s;
    fig.appendChild(im);
    fig.appendChild(cap);
    ladder.appendChild(fig);
  }
  secSize.appendChild(ladder);
  aside.appendChild(secSize);

  const meta = el('div', 'meta');
  meta.style.marginTop = '12px';
  meta.innerHTML =
    '<div><span class="k">名称 </span>' + v.zh + '（' + v.name + '）</div>' +
    '<div><span class="k">序号 </span>' + v.index + '</div>' +
    '<div><span class="k">路径 </span>' + v.path + '</div>';
  aside.appendChild(meta);

  const secAct = el('div', 'side-sec');
  secAct.appendChild(el('div', 'side-label', '复制 / 下载'));
  const grid = el('div', 'grid2');
  const addBtn = (text, fn, disabled, title) => {
    const b = el('button', '');
    b.type = 'button';
    b.textContent = text;
    if (disabled) {
      b.disabled = true;
      b.title = title || '';
    }
    b.addEventListener('click', fn);
    grid.appendChild(b);
  };
  addBtn('复制路径', () => copy(v.path, '已复制路径'));
  addBtn('复制 img 标签', () => copy('<img src="' + v.path + '" alt="' + v.name + '">', '已复制 img 标签'));
  addBtn('复制 <use> 片段', () => copy(useSnippet(v), '已复制 <use> 片段'));
  addBtn('复制 sprite 引用', () => copy(spriteRef(v), '已复制 sprite 引用'));
  addBtn('复制整组 <use>', () => copy(groupSnippet(v), '已复制整组 ' + groupVariants(v).length + ' 个 <use> 片段'));
  addBtn('下载 SVG', () => downloadSvg(v));
  addBtn('下载整组 SVG', () => downloadGroupSvg(v), !remote, '本地打开不可用，请用线上站点');
  addBtn('复制源码', () => copySource(v), !remote, '本地打开不可用，请用线上站点');
  addBtn('mask 片段', () => copyMask(v));
  addBtn('data URI', () => copyDataUri(v), !remote, '本地打开不可用，请用线上站点');
  addBtn('React', () => copy(reactSnippet(v), '已复制 React 组件'));
  addBtn('Vue', () => copy(vueSnippet(v), '已复制 Vue 组件'));
  secAct.appendChild(grid);
  if (!remote) {
    secAct.appendChild(el('div', 'hint', '本地双击打开时浏览器不允许跨文件 <use> 引用，sprite 片段请用线上站点或本地起服务预览。'));
  }
  aside.appendChild(secAct);

  const secPng = el('div', 'side-sec');
  secPng.appendChild(el('div', 'side-label', '导出 PNG'));
  const prow = el('div', 'pngrow');
  for (const s of PNG_SIZES) {
    const b = el('button', '');
    b.type = 'button';
    b.textContent = s;
    b.title = '导出 ' + s + '×' + s + ' 透明 PNG';
    b.addEventListener('click', () => exportPng(v, s));
    prow.appendChild(b);
  }
  secPng.appendChild(prow);
  if (!remote) {
    secPng.appendChild(el('div', 'hint', '本地双击打开时浏览器会阻止 canvas 导出，请用线上站点。'));
  }
  aside.appendChild(secPng);
}

function renderSelbar() {
  selcount.textContent = selected.size;
  selbar.classList.toggle('show', selected.size > 0);
  if (typeof syncSelectPage === 'function') syncSelectPage();
}

/* ---------- 批量操作：全选本页 / ZIP / 清单 ---------- */

const META = new Map();
for (const animal of DATA) for (const v of animal.variants) META.set(v.path, Object.assign({ animal: animal.name }, v));

function selectPageBtn() {
  return document.getElementById('selectpage');
}

function pageTiles() {
  return [...grid.querySelectorAll('.card:not(.hidden) .tile')];
}

function syncSelectPage() {
  const btn = selectPageBtn();
  if (!btn) return;
  const paths = pageTiles().map((t) => t.dataset.path);
  const all = paths.length > 0 && paths.every((p) => selected.has(p));
  btn.textContent = all ? '取消本页' : '全选本页';
  btn.classList.toggle('active', all);
}

selectPageBtn().addEventListener('click', () => {
  const tiles = pageTiles();
  const paths = tiles.map((t) => t.dataset.path);
  const all = paths.length > 0 && paths.every((p) => selected.has(p));
  for (const t of tiles) {
    const p = t.dataset.path;
    if (all) {
      selected.delete(p);
      t.classList.remove('selected');
    } else {
      selected.add(p);
      t.classList.add('selected');
    }
  }
  renderSelbar();
  toast((all ? '已取消本页 ' : '已选中本页 ') + paths.length + ' 个图标');
});

/* CRC32 与最小 ZIP 写入：store 与 deflate 两种方式，不依赖第三方库 */

const CRC_TABLE = new Uint32Array(256).map((_, n) => {
  let c = n;
  for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});

function crc32(bytes) {
  let c = 0xffffffff;
  for (let i = 0; i < bytes.length; i += 1) c = CRC_TABLE[(c ^ bytes[i]) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

async function deflateRaw(bytes) {
  if (typeof CompressionStream === 'undefined') return null;
  const stream = new Blob([bytes]).stream().pipeThrough(new CompressionStream('deflate-raw'));
  return new Uint8Array(await new Response(stream).arrayBuffer());
}

function dosStamp(d) {
  const time = ((d.getHours() << 11) | (d.getMinutes() << 5) | ((d.getSeconds() / 2) | 0)) & 0xffff;
  const date = (((d.getFullYear() - 1980) << 9) | ((d.getMonth() + 1) << 5) | d.getDate()) & 0xffff;
  return { time, date };
}

async function makeZip(files) {
  const enc = new TextEncoder();
  const { time, date } = dosStamp(new Date());
  const chunks = [];
  const central = [];
  let offset = 0;

  for (const f of files) {
    const nameBytes = enc.encode(f.name);
    const raw = f.data;
    const crc = crc32(raw);
    let body = await deflateRaw(raw);
    let method = 8;
    if (!body || body.length >= raw.length) {
      body = raw;
      method = 0;
    }

    const local = new Uint8Array(30 + nameBytes.length);
    const lv = new DataView(local.buffer);
    lv.setUint32(0, 0x04034b50, true);
    lv.setUint16(4, 20, true);
    lv.setUint16(6, 0x0800, true);
    lv.setUint16(8, method, true);
    lv.setUint16(10, time, true);
    lv.setUint16(12, date, true);
    lv.setUint32(14, crc, true);
    lv.setUint32(18, body.length, true);
    lv.setUint32(22, raw.length, true);
    lv.setUint16(26, nameBytes.length, true);
    lv.setUint16(28, 0, true);
    local.set(nameBytes, 30);

    const cen = new Uint8Array(46 + nameBytes.length);
    const cv = new DataView(cen.buffer);
    cv.setUint32(0, 0x02014b50, true);
    cv.setUint16(4, 20, true);
    cv.setUint16(6, 20, true);
    cv.setUint16(8, 0x0800, true);
    cv.setUint16(10, method, true);
    cv.setUint16(12, time, true);
    cv.setUint16(14, date, true);
    cv.setUint32(16, crc, true);
    cv.setUint32(20, body.length, true);
    cv.setUint32(24, raw.length, true);
    cv.setUint16(28, nameBytes.length, true);
    cv.setUint32(42, offset, true);
    cen.set(nameBytes, 46);

    chunks.push(local, body);
    central.push(cen);
    offset += local.length + body.length;
  }

  const centralSize = central.reduce((n, c) => n + c.length, 0);
  const eocd = new Uint8Array(22);
  const ev = new DataView(eocd.buffer);
  ev.setUint32(0, 0x06054b50, true);
  ev.setUint16(8, files.length, true);
  ev.setUint16(10, files.length, true);
  ev.setUint32(12, centralSize, true);
  ev.setUint32(16, offset, true);
  return new Blob([...chunks, ...central, eocd], { type: 'application/zip' });
}

function manifestRows() {
  return [...selected].sort().map((p) => META.get(p)).filter(Boolean);
}

async function mapLimit(items, limit, fn) {
  const out = new Array(items.length);
  let next = 0;
  const worker = async () => {
    while (next < items.length) {
      const i = next;
      next += 1;
      out[i] = await fn(items[i], i);
    }
  };
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, worker));
  return out;
}

async function downloadGroupSvg(v) {
  if (!needRemote('本地双击打开无法读取 SVG，请用线上站点下载整组')) return;
  const dir = v.path.split('/')[1];
  const list = groupVariants(v);
  toast('打包中 0 / ' + list.length);

  let done = 0;
  try {
    const entries = await mapLimit(list, 10, async (x) => {
      const res = await fetch(x.path);
      if (!res.ok) throw new Error(x.path + ' 读取失败（HTTP ' + res.status + '）');
      const bytes = new Uint8Array(await res.arrayBuffer());
      done += 1;
      toast('打包中 ' + done + ' / ' + list.length);
      return { name: basename(x.path) + '.svg', data: bytes };
    });

    const blob = await makeZip(entries);
    const url = URL.createObjectURL(blob);
    triggerDownload(url, dir + '-svg-' + list.length + '.zip');
    toast('已下载整组 ' + list.length + ' 个 SVG');
    setTimeout(() => URL.revokeObjectURL(url), 10000);
  } catch (err) {
    toast('打包失败：' + err.message);
  }
}

async function downloadZip() {
  if (!needRemote('本地双击打开无法读取 SVG，请用线上站点打包')) return;
  const paths = [...selected].sort();
  if (paths.length === 0) return toast('还没有选中图标');

  toast('打包中 0 / ' + paths.length);
  let done = 0;
  try {
    const entries = await mapLimit(paths, 10, async (path) => {
      const res = await fetch(path);
      if (!res.ok) throw new Error(path + ' 读取失败（HTTP ' + res.status + '）');
      const bytes = new Uint8Array(await res.arrayBuffer());
      done += 1;
      if (done % 12 === 0 || done === paths.length) toast('打包中 ' + done + ' / ' + paths.length);
      return { name: basename(path) + '.svg', data: bytes };
    });

    const manifest = manifestRows().map((v) => ({ zh: v.zh, animal: v.animal, file: v.name, index: v.index, path: v.path }));
    entries.push({ name: 'manifest.json', data: new TextEncoder().encode(JSON.stringify(manifest, null, 2) + '\\n') });

    const blob = await makeZip(entries);
    const url = URL.createObjectURL(blob);
    triggerDownload(url, 'animals-' + paths.length + '.zip');
    setTimeout(() => URL.revokeObjectURL(url), 5000);
    toast('已打包 ' + paths.length + ' 个图标，' + Math.round(blob.size / 1024) + ' KB');
  } catch (err) {
    toast('打包失败：' + err.message);
  }
}

function csvCell(value) {
  const s = String(value == null ? '' : value);
  return /[",\\n]/.test(s) ? '"' + s.split('"').join('""') + '"' : s;
}

function downloadManifest(kind) {
  const rows = manifestRows();
  if (rows.length === 0) return toast('还没有选中图标');

  let blob;
  let name;
  if (kind === 'csv') {
    const lines = ['中文名,目录名,文件名,序号,路径'].concat(
      rows.map((v) => [v.zh, v.animal, v.name, v.index, v.path].map(csvCell).join(','))
    );
    blob = new Blob(['\\ufeff' + lines.join('\\n') + '\\n'], { type: 'text/csv;charset=utf-8' });
    name = 'animals-' + rows.length + '.csv';
  } else {
    const data = rows.map((v) => ({ zh: v.zh, animal: v.animal, file: v.name, index: v.index, path: v.path }));
    blob = new Blob([JSON.stringify(data, null, 2) + '\\n'], { type: 'application/json' });
    name = 'animals-' + rows.length + '.json';
  }

  const url = URL.createObjectURL(blob);
  triggerDownload(url, name);
  setTimeout(() => URL.revokeObjectURL(url), 5000);
  toast('已导出 ' + name);
}

document.getElementById('zipall').addEventListener('click', downloadZip);
document.getElementById('csvall').addEventListener('click', () => downloadManifest('csv'));
document.getElementById('jsonall').addEventListener('click', () => downloadManifest('json'));

document.getElementById('clearall').addEventListener('click', () => {
  selected.clear();
  document.querySelectorAll('.tile.selected').forEach(t => t.classList.remove('selected'));
  renderSelbar();
});

document.getElementById('copyall').addEventListener('click', () => {
  copy([...selected].join('\\n'), '已复制 ' + selected.size + ' 条路径');
});

async function copy(text, msg) {
  try {
    await navigator.clipboard.writeText(text);
  } catch (err) {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    ta.remove();
  }
  toast(msg);
}

let toastTimer;
function toast(msg) {
  toastEl.textContent = msg;
  toastEl.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toastEl.classList.remove('show'), 1600);
}

const PAGE_SIZE = 24;
let page = 0;
const cards = [...grid.children];
const pageCount = Math.max(1, Math.ceil(cards.length / PAGE_SIZE));
const pager = document.getElementById('pager');
const pagesEl = document.getElementById('pages');
const pageinfo = document.getElementById('pageinfo');
const prevBtn = document.getElementById('prev');
const nextBtn = document.getElementById('next');

function query() {
  return document.getElementById('q').value.trim().toLowerCase();
}

function isMatch(card, q) {
  // 中文名与目录名按包含匹配；拼音按前缀匹配，避免 ji 命中「长颈鹿」
  return !q ||
    card.dataset.search.includes(q) ||
    card.dataset.pinyin.split(' ').some((p) => p && p.startsWith(q));
}

function apply() {
  const q = query();
  const searching = q.length > 0;
  let shown = 0;
  cards.forEach((card, i) => {
    const hit = isMatch(card, q);
    const onPage = i >= page * PAGE_SIZE && i < (page + 1) * PAGE_SIZE;
    const visible = hit && (searching || onPage);
    card.classList.toggle('hidden', !visible);
    if (visible) shown += 1;
  });

  pager.classList.toggle('hidden', searching);
  if (searching) {
    pageinfo.textContent = '搜索到 ' + shown + ' 种';
    return;
  }
  pageinfo.textContent = '第 ' + (page + 1) + ' / ' + pageCount + ' 页 · 共 ' + cards.length + ' 种';
  if (typeof syncSelectPage === 'function') syncSelectPage();
  pagesEl.innerHTML = '';
  for (let i = 0; i < pageCount; i += 1) {
    const b = el('button', i === page ? 'active' : '', String(i + 1));
    b.type = 'button';
    b.addEventListener('click', () => go(i));
    pagesEl.appendChild(b);
  }
  prevBtn.disabled = page === 0;
  nextBtn.disabled = page === pageCount - 1;
}

function go(i) {
  page = Math.max(0, Math.min(pageCount - 1, i));
  apply();
  if (window.scrollY > 0) window.scrollTo({ top: 0, behavior: 'smooth' });
}

prevBtn.addEventListener('click', () => go(page - 1));
nextBtn.addEventListener('click', () => go(page + 1));
document.getElementById('q').addEventListener('input', apply);
apply();

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    selected.clear();
    document.querySelectorAll('.tile.selected').forEach(t => t.classList.remove('selected'));
    renderSelbar();
  }
});
</script>
</body>
</html>
"""


def main():
    if not os.path.isfile(INDEX):
        sys.exit("✖ 未找到 icons/index.json")

    with open(INDEX, encoding="utf-8") as fh:
        order = json.load(fh)

    data = []
    total = 0
    missing_zh = []
    missing_pinyin = []
    missing_alias_pinyin = []
    for name in order:
        dir_path = os.path.join(ICONS, name)
        if not os.path.isdir(dir_path):
            sys.exit(f"✖ 目录不存在：icons/{name}")

        zh = ZH_NAMES.get(name)
        if not zh:
            missing_zh.append(name)
            continue
        pinyin = PINYIN.get(name)
        if not pinyin:
            missing_pinyin.append(name)
            continue
        aliases = ALIASES.get(name, [])
        alias_pinyin = []
        for alias in aliases:
            ap = ALIAS_PINYIN.get(alias)
            if not ap:
                missing_alias_pinyin.append(alias)
                continue
            alias_pinyin.extend(ap)
            alias_pinyin.extend(ALIAS_EXTRA.get(alias, []))

        variants = []
        for entry in sorted(os.listdir(dir_path)):
            if not entry.endswith(".svg"):
                continue
            stem = entry[: -len(".svg")]
            index = stem.rsplit("-", 1)[-1]
            variants.append(
                {
                    "name": stem,
                    "index": index,
                    "zh": zh,
                    "path": f"icons/{name}/{entry}",
                }
            )

        if not variants:
            sys.exit(f"✖ icons/{name} 下没有 SVG")
        total += len(variants)
        data.append(
            {
                "name": name,
                "zh": zh,
                "aliases": aliases,
                "pinyin": pinyin + alias_pinyin,
                "variants": variants,
            }
        )

    unknown_extra = sorted(set(ALIAS_EXTRA) - {a for v in ALIASES.values() for a in v})
    if unknown_extra:
        sys.exit("✖ ALIAS_EXTRA 里有不属于任何动物的别名：" + "、".join(unknown_extra))

    problems = []
    if missing_zh:
        problems.append("缺少中文名（ZH_NAMES）：" + "、".join(missing_zh))
    if missing_pinyin:
        problems.append("缺少拼音（PINYIN）：" + "、".join(missing_pinyin))
    if missing_alias_pinyin:
        problems.append(
            "缺少别名拼音（ALIAS_PINYIN）：" + "、".join(sorted(set(missing_alias_pinyin)))
        )
    if problems:
        sys.exit("✖ 以下目录信息不全，请在对应表中补充：\n  " + "\n  ".join(problems))

    html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    html = html.replace("__COUNT__", str(total))
    html = html.replace("__FAVICON__", FAVICON)

    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(html)

    size = os.path.getsize(OUTPUT) / 1024
    print(f"✔ 已生成 index.html（{len(data)} 种动物，{total} 个图标，{size:.0f} KB）")


if __name__ == "__main__":
    main()
