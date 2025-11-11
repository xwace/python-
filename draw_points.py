import matplotlib
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation # 导入 FuncAnimation

input_str = input("请输入轮廓点，格式为 x1 y1 x2 y2 x3 y3 ... ：")
try:
    coords = list(map(float, input_str.strip().split()))
except ValueError:
    print("输入格式错误：请确保只输入数值。")
    exit()

if len(coords) % 2 != 0:
    print("输入格式错误：必须是偶数个数字，表示 (x, y) 坐标对。")
    exit()
    
x = coords[::2]
y = coords[1::2]

fig, ax = plt.subplots()
line, = ax.plot([], [], 'b-', marker='o', label='轮廓线')
ax.set_xlim(min(x) - 1, max(x) + 1)
ax.set_ylim(min(y) - 1, max(y) + 1)
ax.set_title('轮廓点动态绘制 (按空格键切换暂停/恢复)')
ax.legend()

current_index = 0
paused = False
ani = None

def init():
    line.set_data([], [])
    return line,

def update(frame):
    global current_index, paused
    
    if paused:
        return line, # 暂停时不更新数据
    
    if current_index < len(x):
        line.set_data(x[:current_index + 1], y[:current_index + 1])
        current_index += 1
    
    return line,

def on_key(event):
    global paused, ani
    if event.key == ' ':
        paused = not paused
        print(f"状态切换：{'暂停' if paused else '继续'}")
        
    elif event.key == 'q': # 按 'q' 键退出
        plt.close(fig)
        
fig.canvas.mpl_connect('key_press_event', on_key)

ani = FuncAnimation(fig, update,blit=True, repeat=False, init_func=init)

plt.show()
