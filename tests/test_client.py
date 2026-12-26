import unittest
import urllib.error
from veida_nano_banana import VeidaNanoBananaClient, select_unlimited_plan


class TestVeidaNanoBananaSDK(unittest.TestCase):
    def test_select_unlimited_plan(self):
        self.assertEqual(select_unlimited_plan("gpt-image-2-6", "2K", 1)["name"], "Basic")
        self.assertEqual(select_unlimited_plan("nano-banana-3", "4K", 2)["name"], "Plus")
        self.assertEqual(select_unlimited_plan("seedream-5-5", "4K", 4)["name"], "Pro")
        self.assertEqual(select_unlimited_plan("nano-banana-3", "4K", 8)["name"], "Max")

    def test_live_mcp_discovery(self):
        client = VeidaNanoBananaClient()
        tools = client.list_mcp_tools()
        self.assertIn("list_veida_models", tools)
        self.assertIn("generate_veida_image", tools)
        self.assertIn("find_veida_tool", tools)

    def test_invalid_key_rejected_with_401(self):
        client = VeidaNanoBananaClient(api_key="sk-invalid-smoke-probe-000")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            client.generate_image("test prompt", model="nano-banana-3")
        self.assertEqual(ctx.exception.code, 401)


if __name__ == "__main__":
    unittest.main()
