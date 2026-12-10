# trc_drive

走行モード管理・テレオペ指令生成・駆動指令の選択（/cmd_vel の送り手はここだけ。/cmd_vel → 車輪は MCU ブリッジの trc_mcu_bridge）

鳥取ローバーチャレンジ 2027 のローバーのソフトの 1 機能（ROS 2 Jazzy）。
ワークスペースのそろえ方・ほかの機能とのつなぎ方（I/F 表）・試験の回し方は [trc2027-rover](https://github.com/Richiesss/trc2027-rover) を参照。

- ほかの機能とは**トピックだけ**でつなぐ（ほかの機能のファイルを import しない。`trc_msgs` だけ可、テストは `trc_sim` も可）
- トピック名・型を変えるときは、先に trc2027-rover の `docs/interface.md` を直す
