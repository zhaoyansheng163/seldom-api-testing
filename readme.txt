如何单独跑一个py
在 pycharm 左下方  terminal

 方式一（推荐）：用 seldom 的方式跑单个文件

  python test_dir/test_base/test_assert.py   -- 验证正常

  或用 seldom CLI（会读取 confrun.py 里的配置）：

  seldom test_dir/test_base/test_assert.py

  方式二：如果你想在 IDE / unittest / pytest 下也能跑，把 base_url 的设置从 __main__ 块提到模块级别，例如在测试文件里：

  import seldom
  from seldom import Seldom

  Seldom.base_url = "https://jsonplaceholder.typicode.com"

  或者用 seldom 提供的 confrun.py 全局配置 + CLI 运行，避免每个文件都写一遍。