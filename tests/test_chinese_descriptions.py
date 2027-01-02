"""中文简介覆盖表回归测试。"""

import unittest
from unittest import mock

from scripts import collect, push_today_updates as push
from scripts import _shared


class ChineseDescriptionsTests(unittest.TestCase):
    def test_reviewed_translations_are_used(self):
        descriptions = _shared.load_chinese_descriptions()
        cases = {
            "llnode/Qtube": "开源鸿蒙视频播放器",
            "azhuge233/mute": "支持按关键词和作者过滤的微博鸿蒙客户端",
            "xiaoli8571/SSRVPN_Harmony": "HarmonyOS NEXT",
            "is-hp-is-mad/Flutify": "Spotify 第三方客户端",
            "EVA-Hollow001/folia-harmonyos": "开源歌词播放器 Folia",
            "Fourleven/counter": "Hermes Agent",
            "geoqypm-bit/arkgravity": "Google Antigravity",
            "hackeris/ParallelWin": "Windows 11",
            "gudianxingkongmeng/wenxi-OH": "文析助手 AsterLink",
        }
        for name, expected in cases.items():
            with self.subTest(project=name):
                self.assertIn(expected, _shared.get_description({"full_name": name}, descriptions))

    def test_missing_entries_fall_back_to_existing_description_zh(self):
        project = {"full_name": "example/app", "description": "English app",
                   "description_zh": "中文应用"}
        self.assertEqual(_shared.get_description(project, {}), "中文应用")
        self.assertEqual(_shared.get_description(project, {"example/app": "人工中文"}), "人工中文")

    def test_missing_entries_fall_back_to_chinese_description_field(self):
        project = {"full_name": "example/app", "description": "巧理邮件客户端"}
        self.assertEqual(_shared.get_description(project, {}), "巧理邮件客户端")
        self.assertEqual(
            _shared.get_description({"full_name": "example/app", "description": "English app"}, {}),
            "",
        )

    def test_table_prefers_manual_translation(self):
        table = collect.build_table([{
            "full_name": "llnode/Qtube",
            "description": "Qtube, an open source video player",
        }], {"llnode/Qtube": "开源鸿蒙视频播放器"})
        self.assertIn("开源鸿蒙视频播放器", table)
        self.assertNotIn("open source video player", table)

    def test_detailed_push_uses_manual_translation(self):
        readme = '<summary><strong>今日更新</strong></summary>统计日期：2026-11-02（UTC）</details>'
        project = {"full_name": "llnode/Qtube", "description": "English app",
                   "latest_release": {"published_at": "2026-11-02T03:00:00Z", "tag_name": "v1"}}
        with mock.patch.object(push, "get_description",
                               return_value="Qtube，开源鸿蒙视频播放器"):
            _, message = push.build_message(readme, [project], detailed=True)
        self.assertIn("Qtube，开源鸿蒙视频播放器", message)
        self.assertNotIn("English app", message)


if __name__ == "__main__":
    unittest.main()
