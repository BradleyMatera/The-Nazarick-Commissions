from source import *
import os
repo=Path('G:/Dev/The-Nazarick-Commissions')
site=repo/'docs';art=site/'art';dist=work/'public-release'
for p in (art,site/'guide',dist):p.mkdir(parents=True,exist_ok=True)
baseurl='https://github.com/BradleyMatera/The-Nazarick-Commissions'
asset='The-Nazarick-Commissions.w3x'

