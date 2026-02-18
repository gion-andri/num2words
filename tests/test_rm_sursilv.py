from unittest import TestCase

from num2words import num2words


class Num2WordsRMTest(TestCase):
    """Test cases for Sursilvan (Romansh) language support."""

    def test_cardinal_basic_numbers(self):
        test_cases = [
            (0, 'nul'),
            (1, 'in'),
            (2, 'dus'),
            (3, 'treis'),
            (4, 'quatter'),
            (5, 'tschun'),
            (6, 'sis'),
            (7, 'siat'),
            (8, 'otg'),
            (9, 'nov'),
            (10, 'diesch'),
            (11, 'endisch'),
            (12, 'dudisch'),
            (13, 'tredisch'),
            (14, 'quitordisch'),
            (15, 'quendisch'),
            (16, 'sedisch'),
            (17, 'gissiat'),
            (18, 'schotg'),
            (19, 'scheniv'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_twenties(self):
        test_cases = [
            (20, 'vegn'),
            (21, 'ventgin'),
            (22, 'ventgadus'),
            (23, 'ventgatreis'),
            (24, 'ventgaquatter'),
            (25, 'ventgatschun'),
            (26, 'ventgasis'),
            (27, 'ventgasiat'),
            (28, 'ventgotg'),
            (29, 'ventganov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_thirties(self):
        test_cases = [
            (30, 'trenta'),
            (31, 'trentin'),
            (32, 'trentadus'),
            (33, 'trentatreis'),
            (34, 'trentaquatter'),
            (35, 'trentatschun'),
            (36, 'trentasis'),
            (37, 'trentasiat'),
            (38, 'trentotg'),
            (39, 'trentanov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_forties(self):
        test_cases = [
            (40, 'curonta'),
            (41, 'curontin'),
            (42, 'curontadus'),
            (43, 'curontatreis'),
            (44, 'curontaquatter'),
            (45, 'curontatschun'),
            (46, 'curontasis'),
            (47, 'curontasiat'),
            (48, 'curontotg'),
            (49, 'curontanov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_fifties(self):
        test_cases = [
            (50, 'tschunconta'),
            (51, 'tschuncontin'),
            (52, 'tschuncontadus'),
            (53, 'tschuncontatreis'),
            (54, 'tschuncontaquatter'),
            (55, 'tschuncontatschun'),
            (56, 'tschuncontasis'),
            (57, 'tschuncontasiat'),
            (58, 'tschuncontotg'),
            (59, 'tschuncontanov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_sixties(self):
        test_cases = [
            (60, 'sissonta'),
            (61, 'sissontin'),
            (62, 'sissontadus'),
            (63, 'sissontatreis'),
            (64, 'sissontaquatter'),
            (65, 'sissontatschun'),
            (66, 'sissontasis'),
            (67, 'sissontasiat'),
            (68, 'sissontotg'),
            (69, 'sissontanov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_seventies(self):
        test_cases = [
            (70, 'siatonta'),
            (71, 'siatontin'),
            (72, 'siatontadus'),
            (73, 'siatontatreis'),
            (74, 'siatontaquatter'),
            (75, 'siatontatschun'),
            (76, 'siatontasis'),
            (77, 'siatontasiat'),
            (78, 'siatontotg'),
            (79, 'siatontanov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_eighties(self):
        test_cases = [
            (80, 'otgonta'),
            (81, 'otgontin'),
            (82, 'otgontadus'),
            (83, 'otgontatreis'),
            (84, 'otgontaquatter'),
            (85, 'otgontatschun'),
            (86, 'otgontasis'),
            (87, 'otgontasiat'),
            (88, 'otgontotg'),
            (89, 'otgontanov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_nineties(self):
        test_cases = [
            (90, 'novonta'),
            (91, 'novontin'),
            (92, 'novontadus'),
            (93, 'novontatreis'),
            (94, 'novontaquatter'),
            (95, 'novontatschun'),
            (96, 'novontasis'),
            (97, 'novontasiat'),
            (98, 'novontotg'),
            (99, 'novontanov'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_hundreds(self):
        test_cases = [
            (100, 'tschien'),
            (101, 'tschienedin'),
            (102, 'tschienedus'),
            (103, 'tschienetreis'),
            (104, 'tschienequatter'),
            (105, 'tschienetschun'),
            (106, 'tschienesis'),
            (107, 'tschienesiat'),
            (108, 'tschienedotg'),
            (109, 'tschienenov'),
            (110, 'tschienediesch'),
            (111, 'tschienedendisch'),
            (112, 'tschienedudisch'),
            (113, 'tschienetredisch'),
            (114, 'tschienequitordisch'),
            (115, 'tschienequendisch'),
            (116, 'tschienesedisch'),
            (117, 'tschienegissiat'),
            (118, 'tschieneschotg'),
            (119, 'tschienescheniv'),
            (120, 'tschienevegn'),
            (121, 'tschieneventgin'),
            (122, 'tschieneventgadus'),
            (130, 'tschienetrenta'),
            (131, 'tschienetrentin'),
            (140, 'tschiencuronta'),
            (141, 'tschiencurontin'),
            (150, 'tschientschunconta'),
            (151, 'tschientschuncontin'),
            (160, 'tschiensissonta'),
            (161, 'tschiensissontin'),
            (170, 'tschiensiatonta'),
            (171, 'tschiensiatontin'),
            (180, 'tschienotgonta'),
            (181, 'tschienotgontin'),
            (190, 'tschiennovonta'),
            (191, 'tschiennovontin'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_hundreds_multiples(self):
        test_cases = [
            (200, 'duatschien'),
            (201, 'duatschienedin'),
            (300, 'treitschien'),
            (301, 'treitschienedin'),
            (400, 'quattertschien'),
            (401, 'quattertschienedin'),
            (500, 'tschuntschien'),
            (501, 'tschuntschienedin'),
            (600, 'sistschien'),
            (601, 'sistschienedin'),
            (700, 'siattschien'),
            (701, 'siattschienedin'),
            (800, 'otgtschien'),
            (801, 'otgtschienedin'),
            (900, 'novtschien'),
            (901, 'novtschienedin'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_thousands(self):
        test_cases = [
            (1000, 'melli'),
            (1001, 'melli edin'),
            (1002, 'mellidus'),
            (1003, 'mellitreis'),
            (1004, 'melliquatter'),
            (1005, 'mellitschun'),
            (1006, 'mellisis'),
            (1007, 'mellisiat'),
            (1008, 'melliotg'),
            (1009, 'mellinov'),
            (1010, 'mellidiesch'),
            (1100, 'mellitschien'),
            (1101, 'mellitschienedin'),
            (1111, 'mellitschienedendisch'),
            (2000, 'dusmelli'),
            (3000, 'treismelli'),
            (4000, 'quattermelli'),
            (5000, 'tschunmelli'),
            (6000, 'sismelli'),
            (7000, 'siatmelli'),
            (8000, 'otgmelli'),
            (9000, 'novmelli'),
            (10000, 'dieschmelli'),
            (100000, 'tschienmelli'),
            (110000, 'tschienedieschmelli'),
            (120000, 'tschienevegnmelli'),
            (200000, 'duatschienmelli'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_cardinal_millions_and_above(self):
        test_cases = [
            (1000000, 'in milliun'),
            (1100000, 'in milliun e tschienmelli'),
            (2000000, 'dus milliui'),
            (3000000, 'treis milliui'),
            (10000000, 'diesch milliui'),
            (1000000000, 'ina milliarda'),
            (1000000000000, 'in billiun'),
            (1000000000000000, 'ina billiarda'),
            (1000000000000000000, 'in trilliun'),
            (1000000000000000000000, 'ina trilliarda'),
            (1000000000000000000000000, 'in quadrilliun'),
            (1000000000000000000000000000, 'ina quadrilliarda'),
            (1000000000000000000000000000000, 'in quintilliun'),
            (1000000000000000000000000000000000, 'ina quintilliarda'),
            (1000000000000000000000000000000000000, 'in sextilliun'),
            (1000000000000000000000000000000000000000, 'ina sextilliarda'),
            (1000000000000000000000000000000000000000000, 'in septilliun'),
            (1000000000000000000000000000000000000000000000, 'ina septilliarda'),
            (1000000000000000000000000000000000000000000000000, 'in otilliun'),
            (1000000000000000000000000000000000000000000000000000, 'ina otilliarda'),
            (1000000000000000000000000000000000000000000000000000000, 'in novilliun'),
            (1000000000000000000000000000000000000000000000000000000000, 'ina novilliarda'),
            (1000000000000000000000000000000000000000000000000000000000000, 'in decilliun'),
            (1000000000000000000000000000000000000000000000000000000000000000, 'ina decilliarda'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm'), expected)

    def test_ordinal_basic_numbers(self):
        test_cases = [
            (0, 'nullavel'),
            (1, 'emprem'),
            (2, 'secund'),
            (3, 'tierz'),
            (4, 'quart'),
            (5, 'tschunavel'),
            (6, 'sisavel'),
            (7, 'siatavel'),
            (8, 'otgavel'),
            (9, 'novavel'),
            (10, 'dieschavel'),
            (11, 'endischavel'),
            (12, 'dudischavel'),
            (13, 'tredischavel'),
            (14, 'quitordischavel'),
            (15, 'quendischavel'),
            (16, 'sedischavel'),
            (17, 'gissiatavel'),
            (18, 'schotgavel'),
            (19, 'schenivavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_twenties(self):
        test_cases = [
            (20, 'vegnavel'),
            (21, 'ventginavel'),
            (22, 'ventgadusavel'),
            (23, 'ventgatreisavel'),
            (24, 'ventgaquatteravel'),
            (25, 'ventgatschunavel'),
            (26, 'ventgasisavel'),
            (27, 'ventgasiatavel'),
            (28, 'ventgotgavel'),
            (29, 'ventganovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_thirties(self):
        test_cases = [
            (30, 'trentaavel'),
            (31, 'trentinavel'),
            (32, 'trentadusavel'),
            (33, 'trentatreisavel'),
            (34, 'trentaquatteravel'),
            (35, 'trentatschunavel'),
            (36, 'trentasisavel'),
            (37, 'trentasiatavel'),
            (38, 'trentotgavel'),
            (39, 'trentanovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_forties(self):
        test_cases = [
            (40, 'curontaavel'),
            (41, 'curontinavel'),
            (42, 'curontadusavel'),
            (43, 'curontatreisavel'),
            (44, 'curontaquatteravel'),
            (45, 'curontatschunavel'),
            (46, 'curontasisavel'),
            (47, 'curontasiatavel'),
            (48, 'curontotgavel'),
            (49, 'curontanovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_fifties(self):
        test_cases = [
            (50, 'tschuncontaavel'),
            (51, 'tschuncontinavel'),
            (52, 'tschuncontadusavel'),
            (53, 'tschuncontatreisavel'),
            (54, 'tschuncontaquatteravel'),
            (55, 'tschuncontatschunavel'),
            (56, 'tschuncontasisavel'),
            (57, 'tschuncontasiatavel'),
            (58, 'tschuncontotgavel'),
            (59, 'tschuncontanovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_sixties(self):
        test_cases = [
            (60, 'sissontaavel'),
            (61, 'sissontinavel'),
            (62, 'sissontadusavel'),
            (63, 'sissontatreisavel'),
            (64, 'sissontaquatteravel'),
            (65, 'sissontatschunavel'),
            (66, 'sissontasisavel'),
            (67, 'sissontasiatavel'),
            (68, 'sissontotgavel'),
            (69, 'sissontanovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_seventies(self):
        test_cases = [
            (70, 'siatontaavel'),
            (71, 'siatontinavel'),
            (72, 'siatontadusavel'),
            (73, 'siatontatreisavel'),
            (74, 'siatontaquatteravel'),
            (75, 'siatontatschunavel'),
            (76, 'siatontasisavel'),
            (77, 'siatontasiatavel'),
            (78, 'siatontotgavel'),
            (79, 'siatontanovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_eighties(self):
        test_cases = [
            (80, 'otgontaavel'),
            (81, 'otgontinavel'),
            (82, 'otgontadusavel'),
            (83, 'otgontatreisavel'),
            (84, 'otgontaquatteravel'),
            (85, 'otgontatschunavel'),
            (86, 'otgontasisavel'),
            (87, 'otgontasiatavel'),
            (88, 'otgontotgavel'),
            (89, 'otgontanovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_nineties(self):
        test_cases = [
            (90, 'novontaavel'),
            (91, 'novontinavel'),
            (92, 'novontadusavel'),
            (93, 'novontatreisavel'),
            (94, 'novontaquatteravel'),
            (95, 'novontatschunavel'),
            (96, 'novontasisavel'),
            (97, 'novontasiatavel'),
            (98, 'novontotgavel'),
            (99, 'novontanovavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_hundreds(self):
        test_cases = [
            (100, 'tschienavel'),
            (101, 'tschienedinavel'),
            (102, 'tschienedusavel'),
            (103, 'tschienetreisavel'),
            (104, 'tschienequatteravel'),
            (105, 'tschienetschunavel'),
            (106, 'tschienesisavel'),
            (107, 'tschienesiatavel'),
            (108, 'tschienedotgavel'),
            (109, 'tschienenovavel'),
            (110, 'tschienedieschavel'),
            (111, 'tschienedendischavel'),
            (112, 'tschienedudischavel'),
            (113, 'tschienetredischavel'),
            (114, 'tschienequitordischavel'),
            (115, 'tschienequendischavel'),
            (116, 'tschienesedischavel'),
            (117, 'tschienegissiatavel'),
            (118, 'tschieneschotgavel'),
            (119, 'tschieneschenivavel'),
            (120, 'tschienevegnavel'),
            (121, 'tschieneventginavel'),
            (122, 'tschieneventgadusavel'),
            (130, 'tschienetrentaavel'),
            (131, 'tschienetrentinavel'),
            (140, 'tschienecurontaavel'),
            (141, 'tschienecurontinavel'),
            (150, 'tschienetschuncontaavel'),
            (151, 'tschienetschuncontinavel'),
            (160, 'tschienesissontaavel'),
            (161, 'tschienesissontinavel'),
            (170, 'tschienesiatontaavel'),
            (171, 'tschienesiatontinavel'),
            (180, 'tschienedotgontaavel'),
            (181, 'tschienedotgontinavel'),
            (190, 'tschienenovontaavel'),
            (191, 'tschienenovontinavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_hundreds_multiples(self):
        test_cases = [
            (200, 'duatschienavel'),
            (201, 'duatschienedinavel'),
            (300, 'treitschienavel'),
            (301, 'treitschienedinavel'),
            (400, 'quattertschienavel'),
            (401, 'quattertschienedinavel'),
            (500, 'tschuntschienavel'),
            (501, 'tschuntschienedinavel'),
            (600, 'sitschienavel'),
            (601, 'sitschienedinavel'),
            (700, 'siattschienavel'),
            (701, 'siattschienedinavel'),
            (800, 'otgtschienavel'),
            (801, 'otgtschienedinavel'),
            (900, 'novtschienavel'),
            (901, 'novtschienedinavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_thousands(self):
        test_cases = [
            (1000, 'melliavel'),
            (1001, 'melliinavel'),
            (1002, 'mellidusavel'),
            (1003, 'mellitreisavel'),
            (1004, 'melliquatteravel'),
            (1005, 'mellitschunavel'),
            (1006, 'mellisisavel'),
            (1007, 'mellisiatavel'),
            (1008, 'melliotgavel'),
            (1009, 'mellinovavel'),
            (1010, 'mellidieschavel'),
            (1100, 'mellitschienavel'),
            (1101, 'mellitschienedinavel'),
            (1111, 'mellitschienedendischavel'),
            (2000, 'dusmelliavel'),
            (3000, 'treismelliavel'),
            (4000, 'quattermelliavel'),
            (5000, 'tschunmelliavel'),
            (6000, 'sismelliavel'),
            (7000, 'siatmelliavel'),
            (8000, 'otgmelliavel'),
            (9000, 'novmelliavel'),
            (10000, 'dieschmelliavel'),
            (100000, 'tschienmelliavel'),
            (110000, 'tschienedieschmelliavel'),
            (120000, 'tschienevegnmelliavel'),
            (200000, 'duatschienmelliavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)

    def test_ordinal_millions_and_above(self):
        test_cases = [
            (1000000, 'in milliunavel'),
            (1100000, 'in milliun e tschienmelliavel'),
            (2000000, 'dus milliuiavel'),
            (3000000, 'treis milliuiavel'),
            (10000000, 'diesch milliuiavel'),
            (1000000000, 'ina milliardaavel'),
            (1000000000000, 'in billiunavel'),
            (1000000000000000, 'ina billiardaavel'),
            (1000000000000000000, 'in trilliunavel'),
            (1000000000000000000000, 'ina trilliardaavel'),
            (1000000000000000000000000, 'in quadrilliunavel'),
            (1000000000000000000000000000, 'ina quadrilliardaavel'),
            (1000000000000000000000000000000, 'in quintilliunavel'),
            (1000000000000000000000000000000000, 'ina quintilliardaavel'),
            (1000000000000000000000000000000000000, 'in sextilliunavel'),
            (1000000000000000000000000000000000000000, 'ina sextilliardaavel'),
            (1000000000000000000000000000000000000000000, 'in septilliunavel'),
            (1000000000000000000000000000000000000000000000, 'ina septilliardaavel'),
            (1000000000000000000000000000000000000000000000000, 'in otilliunavel'),
            (1000000000000000000000000000000000000000000000000000, 'ina otilliardaavel'),
            (1000000000000000000000000000000000000000000000000000000, 'in novilliunavel'),
            (1000000000000000000000000000000000000000000000000000000000, 'ina novilliardaavel'),
            (1000000000000000000000000000000000000000000000000000000000000, 'in decilliunavel'),
            (1000000000000000000000000000000000000000000000000000000000000000, 'ina decilliardaavel'),
        ]
        for num, expected in test_cases:
            with self.subTest(num=num):
                self.assertEqual(num2words(num, lang='rm', to='ordinal'), expected)