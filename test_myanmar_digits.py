# -*- coding: utf-8 -*-
import unittest

from mm_phonenumber import MMPhoneNumber


class MyanmarDigitTests(unittest.TestCase):
    def setUp(self):
        self.phone = MMPhoneNumber()

    def test_all_digits(self):
        self.assertEqual(self.phone.sanitize_phonenumber(u"၀၁၂၃၄၅၆၇၈၉"), "0123456789")

    def test_local_and_international(self):
        for source, expected in [
            (u"၀၉-၉၇၁ ၂၃၄၅၆၇", "09971234567"),
            (u"+၉၅ ၉၉၇၁၂၃၄၅၆၇", "+959971234567"),
            (u"၀9၉7၁2၃4၅6၇", "09971234567"),
        ]:
            self.assertEqual(self.phone.sanitize_phonenumber(source), expected)
            self.assertTrue(self.phone.is_valid_mm_phonenumber(source))
            self.assertEqual(self.phone.get_telecom_name(source),
                             self.phone.get_telecom_name(expected))
            self.assertEqual(self.phone.get_phone_network_type(source),
                             self.phone.get_phone_network_type(expected))

    def test_wa_is_not_zero(self):
        self.assertFalse(self.phone.is_valid_mm_phonenumber(u"ဝ၉၉၇၁၂၃၄၅၆၇"))

    def test_empty_inputs(self):
        self.assertIsNone(self.phone.sanitize_phonenumber(None))
        self.assertEqual(self.phone.sanitize_phonenumber(""), "")


if __name__ == "__main__":
    unittest.main()
