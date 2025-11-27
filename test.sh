set -e

ffmpeg=./ffmpeg-build/bin/ffmpeg

$ffmpeg \
  -i PM1.mp4 \
  -to 00:00:22.08 \
  -preset veryfast \
  -filter_complex '[0:v]scale=640:360[right_video];color=s=640x360:c=white[left_bg];[left_bg][right_video]hstack=inputs=2[base_video];' \
  -map '[base_video]' \
  -y \
  output1.mp4