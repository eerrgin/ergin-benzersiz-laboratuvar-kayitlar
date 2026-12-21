"""Errors raised while filing a bench record."""


class TezgahHatasi(Exception):
    pass


class EksikAlan(TezgahHatasi):
    pass


class DolapHatasi(TezgahHatasi):
    pass
