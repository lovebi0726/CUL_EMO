from pydub import AudioSegment
import os

def convert_mp3_to_wav(source_folder="ambulance", target_folder="wav_files"):
    """
    将指定文件夹中的所有MP3文件转换为WAV格式
    
    Args:
        source_folder (str): 包含MP3文件的源文件夹路径
        target_folder (str): 输出WAV文件的目标文件夹路径
    """
    # 创建目标文件夹（如果不存在）
    os.makedirs(target_folder, exist_ok=True)
    
    # 检查源文件夹是否存在
    if not os.path.exists(source_folder):
        print(f"错误：源文件夹 '{source_folder}' 不存在")
        return
    
    # 计数器
    converted_count = 0
    error_count = 0
    
    print(f"开始转换 {source_folder} 中的MP3文件...")
    
    # 遍历源文件夹中的所有文件
    for file_name in os.listdir(source_folder):
        if file_name.lower().endswith(".mp3"):
            try:
                # 构建完整路径
                mp3_path = os.path.join(source_folder, file_name)
                base_name = os.path.splitext(file_name)[0]
                wav_path = os.path.join(target_folder, base_name + ".wav")
                
                print(f"正在转换: {file_name}")
                
                # 加载MP3文件
                sound = AudioSegment.from_mp3(mp3_path)
                
                # 导出为WAV格式
                sound.export(wav_path, format="wav")
                
                converted_count += 1
                print(f"✓ 成功转换: {file_name} -> {os.path.basename(wav_path)}")
                
            except Exception as e:
                error_count += 1
                print(f"✗ 转换失败: {file_name} - 错误: {str(e)}")
    
    # 输出转换结果
    print(f"\n转换完成！")
    print(f"成功转换: {converted_count} 个文件")
    print(f"转换失败: {error_count} 个文件")
    print(f"输出文件夹: {target_folder}")

if __name__ == "__main__":
    # 使用默认参数运行转换
    convert_mp3_to_wav()
    
    # 或者你可以指定自定义的文件夹路径：
    # convert_mp3_to_wav("你的MP3文件夹", "你的WAV输出文件夹") 