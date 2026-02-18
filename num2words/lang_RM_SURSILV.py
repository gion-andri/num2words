# -*- coding: utf-8 -*-

from __future__ import unicode_literals

from .lang_EU import Num2Word_EU

# Globals
# -------

ZERO = "nulla"

CARDINAL_WORDS = [
    ZERO, "in", "dus", "treis", "quatter", "tschun", "sis", "siat", "otg",
    "nov", "diesch", "endisch", "dudisch", "tredisch", "quitordisch", "quendisch",
    "sedisch", "gissiat", "schotg", "scheniv", "vegn"
]

ORDINAL_WORDS = [
    ZERO, "emprem", "secund", "tierz", "quart", "tschunavel", "sisavel", "siatavel",
    "otgavel", "novavel", "dieschavel", "endischavel", "dudischavel", "tredischavel",
    "quitordischavel", "quendischavel", "sedischavel", "gissiatavel",
    "schotgavel", "schenivavel", "vegnavel"
]

# The script can extrapolate the missing numbers from the base forms.
STR_TENS = {2: "ventga", 3: "trenta", 4: "curonta", 5: "tschunconta", 6: "sissonta", 7: "siatonta", 8: "otgonta", 9: "novonta" }

# These prefixes are used for extremely big numbers.
EXPONENT_PREFIXES = [
    ZERO, "m", "b", "tr", "quadr", "quint", "sext", "sept", "ot", "nov", "dec"
]


GENERIC_DOLLARS = ('dollar', 'dollars')
GENERIC_CENTS = ('cent', 'cents')
CURRENCIES_UNA = ('GBP')


# Main class
# ==========

class Num2Word_RM_SURSILV(Num2Word_EU):
    CURRENCY_FORMS = {
        'EUR': (('euro', 'euros'), GENERIC_CENTS),
        'USD': (GENERIC_DOLLARS, GENERIC_CENTS),
        'GBP': (('sterlina', 'sterline'), ('penny', 'penny')),
        'CNY': (('yuan', 'yuan'), ('fen', 'fen')),
    }
    MINUS_PREFIX_WORD = "minus "
    FLOAT_INFIX_WORD = " comma "

    def setup(self):
        Num2Word_EU.setup(self)

    def __init__(self):
        pass

    def float_to_words(self, float_number, ordinal=False):
        if ordinal:
            prefix = self.to_ordinal(int(float_number))
        else:
            prefix = self.to_cardinal(int(float_number))
        float_part = str(float_number).split('.')[1]
        postfix = " ".join(
            # Drops the trailing zero and comma
            [self.to_cardinal(int(c)) for c in float_part]
        )
        return prefix + Num2Word_RM_SURSILV.FLOAT_INFIX_WORD + postfix

    def tens_to_cardinal(self, number):
        tens = number // 10
        units = number % 10
        prefix = STR_TENS[tens]
        postfix = omitt_if_zero(CARDINAL_WORDS[units])
        return remove_double_vowels(prefix, postfix)

    def hundreds_to_cardinal(self, number):
        hundreds = number // 100
        if number % 100 == 0:
            prefix = "tschien"
        else:
            prefix = "tschiene"
        if hundreds != 1:
            hundreds_word = CARDINAL_WORDS[hundreds]
            if hundreds_word == "dus":
                hundreds_word = "dua"
            elif hundreds_word[-1] == "s":
                hundreds_word = hundreds_word[:-1]
            prefix = hundreds_word + prefix
        postfix = omitt_if_zero(self.to_cardinal(number % 100))
        return add_separation_d(prefix, postfix)

    def thousands_to_cardinal(self, number):
        thousands = number // 1000
        if thousands == 1:
            prefix = "melli"
        else:
            prefix = self.to_cardinal(thousands) + "melli"
        postfix = omitt_if_zero(self.to_cardinal(number % 1000))
        # "mille" and "mila" don't need any phonetic contractions
        return prefix + postfix

    def big_number_to_cardinal(self, number):
        digits = [c for c in str(number)]
        length = len(digits)
        if length >= 66:
            raise NotImplementedError("The given number is too large.")
        # This is how many digits come before the "illion" term.
        #   tschien milliardas => 3
        #   diesch milliuns => 2
        #   ina billiun => 1
        predigits = length % 3 or 3
        multiplier = digits[:predigits]
        exponent = digits[predigits:]
        # Default infix string: "milliun", "billiarda", "quadrilliun", ecc.
        infix = exponent_length_to_string(len(exponent))
        if multiplier == ["1"]:
            if infix.endswith("illiun"):
                prefix = "in "
            else:
                prefix = "ina "
        else:
            prefix = self.to_cardinal(int("".join(multiplier)))
            # Plural form      ~~~~~~~~~~~
            infix = " " + infix[:-1] + "i"
        # Read as: Does the value of exponent equal 0?
        if set(exponent) != set("0"):
            postfix = self.to_cardinal(int("".join(exponent)))
            if " e " in postfix:
                infix += ", "
            else:
                infix += " e "
        else:
            postfix = ""
        return prefix + infix + postfix

    def to_cardinal(self, number):
        if number < 0:
            string = Num2Word_RM_SURSILV.MINUS_PREFIX_WORD + self.to_cardinal(-number)
        elif int(number) != number:
            string = self.float_to_words(number)
        elif number < 21:
            string = CARDINAL_WORDS[int(number)]
        elif number < 100:
            string = self.tens_to_cardinal(int(number))
        elif number < 1000:
            string = self.hundreds_to_cardinal(int(number))
        elif number < 1000000:
            string = self.thousands_to_cardinal(int(number))
        else:
            string = self.big_number_to_cardinal(number)
        return accentuate(string)

    def to_ordinal(self, number):
        tens = number % 100
        is_outside_teens = not 10 < tens < 20
        if number < 0:
            return Num2Word_RM_SURSILV.MINUS_PREFIX_WORD + self.to_ordinal(-number)
        elif number % 1 != 0:
            return self.float_to_words(number, ordinal=True)
        elif number < 21:
            return ORDINAL_WORDS[int(number)]
        else:
            string = self.to_cardinal(number)
            if string[-3:] == "mil":
                string += "l"
            return string + "avel"

    def to_currency(self, val, currency='EUR', cents=True, separator=' e',
                    adjective=False):
        result = super(Num2Word_RM_SURSILV, self).to_currency(
            val, currency=currency, cents=cents, separator=separator,
            adjective=adjective)
        # Handle exception. In italian language is "un euro",
        # "un dollaro" etc. (not "uno euro", "uno dollaro").
        # There is an exception, some currencies need "una":
        # e.g. "una sterlina"
        if currency in CURRENCIES_UNA:
            list_result = result.split(" ")
            if list_result[0] == "uno":
                list_result[0] = list_result[0].replace("uno", "una")
                result = " ".join(list_result)
        result = result.replace("uno", "un")
        return result

# Utils
# =====


def phonetic_contraction(string):
    return (string
            .replace("oo", "o")  # ex. "centootto"
            .replace("ao", "o")  # ex. "settantaotto"
            .replace("io", "o")  # ex. "ventiotto"
            .replace("au", "u")  # ex. "trentauno"
            .replace("iu", "u")  # ex. "ventiunesimo"
            )


def remove_double_vowels(prefix, suffix):
    vowels = "aeiouAEIOU"

    if suffix and suffix[0] in vowels and prefix and prefix[-1] in vowels:
        prefix = prefix[:-1]

    return prefix + suffix


def add_separation_d(prefix, suffix):
    vowels = "aeiouAEIOU"

    if prefix and suffix and prefix[-1] in vowels and suffix[0] in vowels:
        return prefix + 'd' + suffix
    return prefix + suffix

def exponent_length_to_string(exponent_length):
    # We always assume `exponent` to be a multiple of 3. If it's not true, then
    # Num2Word_IT.big_number_to_cardinal did something wrong.
    prefix = EXPONENT_PREFIXES[exponent_length // 6]
    if exponent_length % 6 == 0:
        return prefix + "illiun"
    else:
        return prefix + "illiarda"


def accentuate(string):
    # This is inefficient: it may do several rewritings when deleting
    # half-sentence accents. However, it is the easiest method and speed is
    # not crucial (duh), so...
    return " ".join(
        # Deletes half-sentence accents and accentuates the last "tre"
        [w.replace("tré", "tre")[:-3] + "tré"
         # We shouldn't accentuate a single "tre": is has to be a composite
         # word.                ~~~~~~~~~~
         if w[-3:] == "tre" and len(w) > 3
         # Deletes half-sentence accents anyway
         #     ~~~~~~~~~~~~~~~~~~~~~~
         else w.replace("tré", "tre")
         for w in string.split()
         ])


def omitt_if_zero(number_to_string):
    return "" if number_to_string == ZERO else number_to_string
