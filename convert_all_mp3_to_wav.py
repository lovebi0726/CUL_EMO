from pydub import AudioSegment
import os

# 源根目录（当前目录）
source_root = os.getcwd()
# 目标根目录
wav_root = os.path.join(source_root, "wav_files")

for dirpath, dirnames, filenames in os.walk(source_root):
    # 跳过wav_files自身，避免递归处理输出目录
    if os.path.abspath(dirpath).startswith(os.path.abspath(wav_root)):
        continue
    for file in filenames:
        if file.lower().endswith(".mp3"):
            mp3_path = os.path.join(dirpath, file)
            # 计算相对路径
            rel_dir = os.path.relpath(dirpath, source_root)
            # 目标目录
            target_dir = os.path.join(wav_root, rel_dir)
            os.makedirs(target_dir, exist_ok=True)
            # 目标文件名
            base_name = os.path.splitext(file)[0]
            wav_path = os.path.join(target_dir, base_name + ".wav")
            try:
                print(f"正在转换: {mp3_path} -> {wav_path}")
                sound = AudioSegment.from_mp3(mp3_path)
                sound.export(wav_path, format="wav")
                print(f"✓ 成功: {wav_path}")
            except Exception as e:
                print(f"✗ 失败: {mp3_path} - 错误: {str(e)}")

print("全部转换完成！") 