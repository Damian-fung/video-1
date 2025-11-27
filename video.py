import subprocess
import os
import shutil
import cv2

def create_chat_style_video():
    # 檢查檔案
    if not os.path.exists('PM1.mp4'):
        raise FileNotFoundError("PM1.mp4 not found")
    
    # 尋找 ffmpeg - 先檢查本地，再檢查系統PATH
    ffmpeg_path = os.path.join(os.path.dirname(__file__), 'ffmpeg-build', 'bin', 'ffmpeg.exe')
    if not os.path.exists(ffmpeg_path):
        ffmpeg_path = shutil.which('ffmpeg')
    if not ffmpeg_path:
        raise FileNotFoundError("FFmpeg not found")

    # 字幕內容（根據你的需要修改）
    full_text = "你好，我叫張玉英我住喺屯門"
    words = list(full_text)  # 逐字分割
    
    # 影片資訊
    video = cv2.VideoCapture('PM1.mp4')
    fps = video.get(cv2.CAP_PROP_FPS)
    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
    video_width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    video_height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
    video.release()
    
    duration = total_frames / fps
    word_interval = duration / len(words)  # 每個字的顯示時間
    
    print(f"影片長度: {duration:.2f}秒")
    print(f"每個字顯示時間: {word_interval:.2f}秒")

    # 生成逐字顯示的ASS字幕檔案
    ass_content = """[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chat,Arial,48,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,3,0,7,10,10,10,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    # 添加逐字顯示的對話
    current_time = 1.0  # 從第1秒開始
    y_position = 500    # 從底部開始
    
    for i in range(len(words)):
        start_time = current_time + (i * word_interval)
        end_time = start_time + word_interval
        
        # 目前顯示的所有文字（從開始到當前字）
        current_display_text = ''.join(words[:i+1])
        
        # 計算時間格式
        start_time_str = f"{int(start_time//3600):01d}:{int((start_time%3600)//60):02d}:{start_time%60:05.2f}"
        end_time_str = f"{int(end_time//3600):01d}:{int((end_time%3600)//60):02d}:{end_time%60:05.2f}"
        
        ass_content += f"Dialogue: 0,{start_time_str},{end_time_str},Chat,,0,0,0,,{current_display_text}\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\\N\n"

    # 寫入ASS檔案
    with open('chat_subtitles.ass', 'w', encoding='utf-8') as f:
        f.write(ass_content)

    # FFmpeg 命令 - 創建左右分屏+字幕
    ffmpeg_command = [
        ffmpeg_path,
        '-i', 'PM1.mp4',          # 輸入影片
        '-to', '00:00:22.08',
        '-filter_complex',
        # 分割畫面：左邊黑色背景，右邊原影片
        '[0:v]scale=640:360[right_video];' +
        'color=s=640x360:c=black[left_bg];' +
        '[left_bg][right_video]hstack=inputs=2[base_video];' +
        # 添加字幕（使用ASS檔案獲得更多樣式控制）
        '[base_video]ass=chat_subtitles.ass:alpha=1[final_video]',
        '-map', '[final_video]',
        '-map', '0:a?',           # 原始音頻
        '-c:v', 'libx264',
        '-c:a', 'aac',
        '-y',                     # 覆蓋現有檔案
        'output_chat_style.mp4'
    ]

    print("開始生成聊天風格影片...")
    try:
        subprocess.run(ffmpeg_command, check=True)
        print("✅ 影片生成成功！輸出檔案：output_chat_style.mp4")
        
        # 清理臨時檔案
        if os.path.exists('chat_subtitles.ass'):
            os.remove('chat_subtitles.ass')
            
    except subprocess.CalledProcessError as e:
        print(f"❌ 生成影片失敗：{e}")
    except Exception as e:
        print(f"❌ 發生錯誤：{e}")

# 如果上面的方法不夠精確，使用這個更進階的方法
def create_advanced_chat_video():
    """更精確地模仿圖片效果"""
    
    # 尋找 ffmpeg - 先檢查本地，再檢查系統PATH
    ffmpeg_path = os.path.join(os.path.dirname(__file__), 'ffmpeg-build', 'bin', 'ffmpeg.exe')
    if not os.path.exists(ffmpeg_path):
        ffmpeg_path = shutil.which('ffmpeg')
    if not ffmpeg_path:
        raise FileNotFoundError("FFmpeg not found")

    # 創建更精確的ASS字幕
    advanced_ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: ChatStyle,Microsoft JhengHei,56,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,3,1,2,50,50,400,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    
    text = "你好，我叫張玉英我住喺屯門"
    words = list(text)
    
    # 逐字顯示時間設定
    base_time = 1.0
    word_duration = 0.8  # 每個字顯示0.8秒
    
    displayed_text = ""
    for i, word in enumerate(words):
        displayed_text += word
        start_time = base_time + (i * word_duration)
        end_time = start_time + word_duration
        
        start_str = f"0:{int(start_time//60):02d}:{start_time%60:05.2f}"
        end_str = f"0:{int(end_time//60):02d}:{end_time%60:05.2f}"
        
        # 使用綠色框框效果
        advanced_ass += f"Dialogue: 0,{start_str},{end_str},ChatStyle,,0,0,0,,{displayed_text}\n"
    
    with open('advanced_subtitles.ass', 'w', encoding='utf-8') as f:
        f.write(advanced_ass)

    # FFmpeg 命令
    ffmpeg_command = [
        ffmpeg_path,
        '-i', 'PM1.mp4',
        '-to', '00:00:22.08',
        '-filter_complex',
        # 創建左右分屏
        '[0:v]scale=640x360,setdar=16/9[scaled];' +
        'color=c=black:s=640x360:r=25[bg];' +
        '[bg][scaled]hstack=2[combined];' +
        # 添加字幕
        '[combined]ass=advanced_subtitles.ssa[out]',
        '-map', '[out]',
        '-map', '0:a?',
        '-c:v', 'libx264',
        '-c:a', 'aac',
        '-y',
        'final_output.mp4'
    ]
    
    try:
        subprocess.run(ffmpeg_command, check=True)
        print("✅ 進階版影片生成成功！")
    except Exception as e:
        print(f"❌ 錯誤：{e}")

if __name__ == "__main__":
    # 先嘗試基本版本
    create_chat_style_video()
    
    # 如果效果不滿意，取消註解下面這行嘗試進階版本
    # create_advanced_chat_video()