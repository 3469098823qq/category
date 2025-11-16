from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size, filename):
    """创建应用图标"""
    # 创建图像
    img = Image.new('RGB', (size, size), color='#4CAF50')
    draw = ImageDraw.Draw(img)

    # 绘制白色矩形（模拟分类的效果）
    rect_color = '#FFFFFF'

    # 计算比例
    scale = size / 512

    # 绘制三个矩形
    rects = [
        (int(80*scale), int(120*scale), int(230*scale), int(320*scale)),
        (int(200*scale), int(180*scale), int(350*scale), int(380*scale)),
        (int(280*scale), int(240*scale), int(430*scale), int(440*scale))
    ]

    for rect in rects:
        draw.rectangle(rect, fill=rect_color)

    # 绘制文字
    try:
        # 尝试使用系统字体
        font_size = int(120 * scale)
        try:
            # Windows
            font = ImageFont.truetype("msyh.ttc", font_size)
        except:
            try:
                # macOS/Linux
                font = ImageFont.truetype("/System/Library/Fonts/STHeiti Light.ttc", font_size)
            except:
                try:
                    font = ImageFont.truetype("arial.ttf", font_size)
                except:
                    font = ImageFont.load_default()

        # 绘制"分"字
        text = "分"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (size - text_width) // 2
        y = int(470 * scale) - text_height // 2

        draw.text((x, y), text, fill='#FFFFFF', font=font)
    except Exception as e:
        print(f"绘制文字时出错: {e}")

    # 保存图像
    img.save(filename, 'PNG')
    print(f"已生成图标: {filename}")

if __name__ == '__main__':
    # 生成两个尺寸的图标
    create_icon(512, 'icon-512.png')
    create_icon(192, 'icon-192.png')
    print("图标生成完成！")
