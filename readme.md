1.draw_points.py可以用空格实现暂停继续
2.viz_contour.py 全部点画出轮廓
输入数据格式：x1 y1 x2 y2 x3 y3
3.scp_log.py实现windows桌面输入ip抓log

打包生成exe文件
pyinstaller --onedir x.py
pyinstaller --onefile x.py

onedir参数生成的internal库会被加密，所以需要从matplot的库拷贝对应的文件，并替换。
库所在位置: D:\miniconda\envs\toexe\Lib\site-packages\matplotlib\mpl-data
