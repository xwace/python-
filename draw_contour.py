import matplotlib.pyplot as plt
import sys

def plot_outline_points():
    """
    提示用户输入 xy xy xy 格式的数据，并画出轮廓点。
    """
    try:
        # 提示用户输入数据
        print("请输入轮廓点数据，格式为: x1 y1 x2 y2 x3 y3 ... (数值间用空格分隔)")
        # 从标准输入读取用户数据
        data_string = input("数据: ")
        
        # 将字符串分割成数值列表
        data_list = [float(item) for item in data_string.split()]
        
        # 检查数据点是否完整 (x 和 y 必须成对出现)
        if len(data_list) % 2 != 0:
            print("错误: 输入的数值数量必须是偶数，以确保 x 和 y 成对。")
            return

        # 分离 x 和 y 坐标
        x_coords = data_list[::2]  # 从第一个元素开始，每隔一个取一个 (x)
        y_coords = data_list[1::2] # 从第二个元素开始，每隔一个取一个 (y)

        # 绘图
        plt.figure(figsize=(8, 6))
        # 使用 '-ok' 绘制连接点（-）、圆圈标记（o）的黑色（k）轮廓线
        # 这类似于 plt.plot(x, y, '-ok') 的用法 [[4](https://www.yumpu.com/xx/document/view/65682574/python)]
        plt.plot(x_coords, y_coords, '-ok', label='Outline Points') 
        
        # 添加图表信息
        plt.title('用户输入的轮廓点')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.grid(True)
        plt.legend()
        plt.axis('equal') # 确保 x 和 y 轴比例一致，更适合轮廓图
        
        # 显示图表
        plt.show()

    except ValueError:
        print("错误: 输入的数据格式不正确。请确保只输入数值和空格。")
        
    except Exception as e:
        print(f"发生了一个错误: {e}")

if __name__ == "__main__":
    plot_outline_points()
