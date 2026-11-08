# QA preview of the 0439 layout (review only; the deliverable is the Resolve timeline)
ffmpeg -v error -y -i work/graded.mov -i renders/zc/zc_0311_v2.mov -i renders/zc/zc_0491_v2.mov \
 -i broll/c1_chase_lathi_v1.mov -i broll/c2_held_on_road_v1.mov -i broll/c3_group_steps_v1.mov \
 -i renders/popups_v1.mov -i renders/captions_v1.mov -i renders/logo_only_shadow_803f.mov -i renders/outro_fadein_v1.mov \
 -i audio/r0439_sfx_transitions_v2.wav -i audio/r0439_sfx_graphics_v2.wav -filter_complex "
[0:v]split[b0][bz];[bz]trim=start_frame=745,setpts=PTS-STARTPTS,crop=iw/1.15:ih/1.15:(iw-iw/1.15)/2:(ih-ih/1.15)/2-15,scale=1080:1920,setpts=PTS+745/30/TB[pz];
[b0][pz]overlay=enable='gte(n,745)':eof_action=pass[v0];
[1:v]setpts=PTS+306/30/TB[z1];[2:v]setpts=PTS+486/30/TB[z2];
[3:v]setpts=PTS+70/30/TB[c1];[4:v]setpts=PTS+367/30/TB[c2];[5:v]setpts=PTS+627/30/TB[c3];[9:v]setpts=PTS+791/30/TB[ou];
[v0][z1]overlay=eof_action=pass[v1];[v1][z2]overlay=eof_action=pass[v2];[v2][c1]overlay=eof_action=pass[v3];[v3][c2]overlay=eof_action=pass[v4];
[v4][c3]overlay=eof_action=pass[v5];[v5][6:v]overlay=eof_action=pass[v6];[v6][7:v]overlay=eof_action=pass[v7];[v7][8:v]overlay=eof_action=pass[v8];
[v8]tpad=stop_mode=clone:stop_duration=6[v8p];[v8p][ou]overlay=eof_action=pass,trim=end_frame=958,scale=540:960[v];
[0:a]apad[va];[va][10:a][11:a]amix=inputs=3:normalize=0:duration=longest,atrim=end=31.93[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k work/qa_preview_v1.mp4
