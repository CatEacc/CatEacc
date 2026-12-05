#!/usr/bin/env python3
"""Auto-generate CatEacc custom GitHub Stats SVG card."""

import json
import math
import os
import urllib.request

USERNAME = os.environ.get("GH_USERNAME", "CatEacc")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "stats_card.svg")

BG_WEBP_B64 = "UklGRrgoAABXRUJQVlA4IKwoAAAw3gCdASptAa4BPkkkj0WioiEiotK5yFAJCWdu0PBM0v5+ffVj/sY49wkBdhBuEJvyPm9OZ6ZK6w/D6bdwd5tvN186L0zOrK3pvH/FNfFf8c+1/zH5t7+p+nf8HoT/JPw5/F/v3I/84tRr8q/s/+54QEA32G/63iZ61Xg//oe4D+XHlp+Nx6v7A/8+/w3/U/xPsef+f+y9Iv1P/8fcT/XX/o8EKNbo399mbJ6kZQKbEcjM2YjctFd3jhuhzwxVeYpkTI74WBb5BKpqZ+T7NJNLfSxIXzvu590IkVMLTH+QGurb10eYJUbVDt5aLuRKpPkm58v2j4Zn/Eztil3ljStNTxb3RnOepDWvBYMdkZxZtTZwqzo0+JEBNHW6QmkNa8d47wbuNMEDOv9xPiqdtpqs8EACNduePPbU1Cth5IZSuqrg8zSnXFtrN4NS5BKqKG3q9CrakZHBQiQhvpMzPPBlr1Y5Jcew2fLNAby3YufVZpRD5EN+7pIp5FOEn/WX/TbKWef59BabEGnjlsdbX8YL2BXqm3tf9d3cBnDafn561/3aPbyFvtiu7t5+H19cu1nPIN7Kl6KlSA0V11YtEHng4PCct3Z7/1yG28FNCNWr6q3/EB4hy6XbcFcYUolk5VVGwh2JihXHRptYySwsDAaZHlV8ke+I0Ma4mURFBUkJ2TJvm9L9hHRuCtIdkb6kXv3iGj6ra+gtvGA2iBcRzMYe8ALo7dJwyCp3usUXT/XUN4u49JQg+rqxJrdCwAg5P3wV6Ah6h7Nozz/giizivGvLVNc5FdrkJA/9kW64JR9cFcMMOzfTDDqt7/fxkDRc0y2hbEERvY3m5t9dB8IWJRbKVV4O4IzxUb2hcG+5ZsEHX4xWMCAnXklyp5Z2kv4HQf+uBfC+d9Opbh/jUaHQ/SYxvZEPiHQybUMgfoh3jYYFvCK8jvQkt916ZmaJAnH7T32Jn82+YnUabvXtF9ROhLHO7dVUBlHXoWSZTJ75aWGdg6vczUx3TG/0huRL1x7qBLoXlKDsvPiUQbR0lO6lRMhaeVEsKGfqe1VksEKybMwvbgu0mmG7431AvPaoP7QblYVmyxV1QzMe62Ryd7BQi8Ut/EAVl80ORZ4+waai6IPAeiuGOD/tjLvCvSF4ExF4l1wY6WhF+jDVIWtn3WP+CqFDZ/8aOuhHrSEg1x0iOhsFu0zhD2J4ufdBfeX5yUcML3XkvvCB93UtWT61VGE+xr4gACGaT7l3+orC/dMW7V5Tg9CY3Pen23X7zJSPnd0Y70sSPuLT0YVP6vqbUDoCOeXzheVrueOXoji2OOy8WPjTfQgW2ga+Q96l3KhXFm7j8+OHGqAgQb0OFZZLZt2Mmwn256mC4E95Slf1A79+qbwflNCV6Ggxy4y5L+18Bo6uUy8zQfBYarCPupyGRPKGEVOxMzPmWy2T85RvwzDKugi/u1jPjjYAysVC+VCYYIIqKtAFnXoHKzsS9tKstwj2vkMPpQdd8Txcg7U7Quj+tvpbeZ5fYGQRc5hRxFSzrxdxIj8hBSl5mfGzvNSx7k5uV0r+nLh8zg3j6wKNKm3KZCpoF0Xi2YE821s8dfrQ2UKz5mQEg9bayF2g5phxM7pjGQsP3h8YSu7K2LHydJ83lszfPZqfbuFSJ71tdqhcV75u+h6xxaLbCbBi4vkY2Rf7ObJWSEpjQbJofDkfbrlXk8jc5CQuApzTneYNhXQjixiiQNz8UeD0HnHHxL+CiVWh3chmr2/OAwFV2KJG7AnVJSCOr4zJ3QnyrF8FFm/jJa0ZRjGBnM1WpHvKu5EIKJ/VRcaeNkMOls1oBO6Y2fQKdCt4iDNnsZ/nB91pHqY8Ow2GAE7pjJ5eihdbCkCcCp2nC4RxyH6fvq0hMpLVaeT5gMggzMBXJWgLcIjVcUcpR1dyean5AXQjQ5MTI8LGt8TXdJGvijpzijEa82jtnDxYJ3btU3Q/F1WwBD+dOnNIqg5kd0dVoV78UDOzNvfi14LjdBknzeA3d/ViIVw65YUNs8qF0sM3suaIPXzmV2mLlGWlww8Ruy1zoUr6ixuIHIMecbq1fYwQEhIrk9vvrxRW+PZuTNU/4jeobi/1aTWaUXsJutkkPkWQYl3Iayqnfi5et3lfH5t2niodT0eMritBeaaFOnLWpNWWHuHnC5uIqT3f2nIMvY6nNFZ3MDyWu1yY+q+GTmFxWOXHexPHoPsep+bbUpOvrTB7eu5qfvYwEXzLjVEUW7Jq4g5X8ckz/8YZprCkdXy7L/IS9/WDaO3BljUtX/cN/pfmdAlPZ+vHUvhAucBSYjaDJgyFubuCY7cRLyNO9XDTP2HSHL+1ThFNa3ma+jvdM3YZG7fDkH5DxYc0sqjYufg0mVRfNdtAAP7+BtJXpWXwpVJcs3C4BEwri67SaCMFaXpM61FTFVmscnFHaNleEGRohMX5Xf2vFpJlBITsx0RHpPYAYXiOkhtWH/55Y4vp/SfFrv1R6B5OKoaU9iRWY5hvwLB+J6tff8uIR1gkEj7pbLIB+runQ5rb96D1AxHuG16F9ma06RXktkDCqZrwbSjjD3+2ENsGaTvjeqaPr9b8Moe4HrWyF3ujqcYHNPdvPb4wQvCF/pS3spjssX3VkjMI6MzYTI9XKv2x1jXT25N8U2N7A/cNKpF1nfb78fgj902Zqqu3+Rl3/kJtiaUjZZOTm/yD7uk4RGvjv0VhYlFeZXQELeIj8wJO4OdUuC8xxJhtWLfzhSIg4D+bu4My28Efa8nJuo3mlEjg0pYuUW3+rzGXfTye87GtS5pB9z5DN9foJZV+YVeOXDbmrnpN/cLxz9GcPaBXGrVMvzkJdtSucjXae5MHQnovgeAUd+6aKODH9IY+QECxb/p7VPViT9vTf6GX0T0ATej7wcs3bYmBV1IaBZhbr0eFQ634le2zO7at5m5ojc1uUDisOm2AtHY9FdtiXE9qA2ce4iSIPrmgYNspyIeiaDg15pwnCQoB+N29Ae/2Fu+4hciohjJtxemJPgtEtt2DB6EuEpcQieoP4ryZX+yv8ScLF2FCoEG752CufHJsQJSVhBAxwPNYBAvjPMApRTzRfnan3/6/b2uEsokZhbD58WRPpWgxUwFDJhO3VPdvvD1nULLKzpMxTYA4UGWEtDfVcjOk9LNHevi3ok1LtHIPogNa2/2oU3LbnFPaU85jDrRLImeIQazGbpbqZxYt7PSe92MRC/0bW83dGZ6dLfjeJYjOAzJcxrHFF0TGpD+wvpAjIqUdl6oVeOFG/65hE3cEG7c3dbDfvjzH08ZjpIxNcYPam3jqpJL2ono/sAw47iXor4oSkZMFJ5HBEh0xU1uo4bT6mdLt+aioUr5QRCoWyNwXnuHD39DTWDmtwyghy3kXXafJIoI5lGXgx/x7W0AoDuoGHho7KHrdRD8bF+wN/R5gfknIDyIH1XS1gShsNNK9zQBapcxgAuUsLDhk9MerTc+GqfGVvvMRHVFxodXtk/mlwQTI0Acq8fLXGn5Qi3pTbMWaRR0NKfByI+/iJ3TfSUMpBuMXGJfZUlC8/5K7qYA5f/zBsEcD0S41iREXuHyz45ulIRoiEoNMGWkBH/YYzlnd+NUcUksH+EDHXoitUg4JUSDGbojro6DgckAfopWj/P+qUKwyu4PvW8VWV6MMAVHPjF9zj5BEroInvafTuV3q4Um1uTKIDvNkLKhobEA36DQpdWr3DOXErVwQ3oifer3F0UQQo/Nm8Sz8oj560cFeXEnEwISuBXxKOkmByMmrziIoeEbQ1uABENRm7Wbhn8US7pHOxxLr56dT+QbelVjQJjwbvQP8gq2B5Wem9yQnlM48LMPCZgp2/7RkP6N6xDigVXpPz4vgkk9yv4qbAwM/RsYqnZQP/Yg1me511fESqyje1Rq1E1c8bCgdMzOhg1dX0IQXRnF5DkM5h8sRFkIojk039PXfdxktjO4iEixxE+6OfR7arH6XbgPO0vY+xeGbgk5gLhZvAlID5Pp2Yh7hD72bQXZESS8y3tp5jPisTIkIJeNUf1XSzc62LsBz0bGHLgwi+7ntPVfthSiBfMtW/HnScmyhXUvalgoIU9uZX63rwJlmr4y/CVhXnfNVePepDLaBObZ61wLsX8Zfk8h3RVN8Coor6LHGMayF5o1lq3JWU8jQrq/hPqnECBASicj86QxjTGIQGnY6kruM+G6e2X18IcfXHfD51XJRjos5dck3vTSbOUZSQzZBw9itOuovMmvikALwvy9PP/zp7MbCUyrm3v0GfTu56PPfPIIvXO3UiZvkx45gmmXNdOwQkUbGcfrmAaVGeUlCeDqESvTosJc1uHpgh6YUb2ZsRYDyxDspara0bOMJqtoXAis3Q1H6IUBbzddazg5LKci7gScFLkkAIicRVniU6QSx5v3cNwRdfGrDPMq9FHEK+pAR3wDQ1L6raykWdnuwhwNUcXqxDGHFJKMQTTNbTUqku+Yo+2EaWWwT3fN43BS7ESK64KJ9CaYzEMz3dVTdhuNgKM+UWLgvW/f14vRsz3pdup9dH2TX6sHF8i1++VPToUkicq7Z4bVOeCqBqhs0RJ9NOJCZc8260zkZZOFFZDym+eoeZOry0Xqw1fXW+ZuCEZwL/xU7H24YlfQP0z4yWTEgWVmCXkfrOxmPgguwVp99pXHBkED5eG84Go8ofEEvKN6JFwlkdvG7qzqSCFHRcUE8z55URdVwUpwzFIEn0eUrE3NXXkTsCnN90u17632S49CVAdMEERi1JMx9JxvC5pJX3b6cqneIiWJLAVlQASBDwo8BfYKZJ6o0QTsEbRW9EvKSbQFtHiujsWrQvFtWvtveX5uFvhxD90ycT7i2fa3fSpejHC9RCnU8XcRdguUzD99etpYTY3LFGOPdAgL+gn9Jjm/TQr2zCPAfc5jec4MJxE4X3Uhv/KK8kMUka/1wLVj0Tbb31CzB5i+AzmdkLo6Bbzu6GsPN9OpBBygtso9y2lL+uz4jnXUNiQ2IjB3NIGlVaX4TnaeKvEuJb1dbHMkOzCu9/cfRmfh/C/0BeBOsYR3glp6npi5uqVeMix6tSYjzTpwA4FS7XlOqr3wbUEri4FGKW14GoKEWqlo5bimeEaHi7oDkKstl0bXwLnmfUBkSZK0hFhmvklSz/GclETl+xYBzzBRTtyawMuq0rxSyLulenNQ5k+A3iF2LzN0OCq3aY6rS7dgczqQ26aneE4SjT5xY4yYnRxVTaOMqRW6Bm2oArSX+9rLCPPHyuYmwbzFTcZZyQlvesB/jhnFJaU6DZRhB335UdI6Kz7JkkHlnQ8oJ/tLCFnpiUVFA3SdyqkZIfzdBwXQRXBKyb3fOpE37CKA6m/pM4sJWHhLfhxRum92KWZ8SrJ+lQSVMX0/zB8+Y4dVLs0sO9CI3pJkfcPGung1Fd7ehpDZLs/te3FDGUmftDOq7xP3BUNVKKjM27I83uLNaTOzlJ5gWglIUOtNJ1FjCacthvilMOhisNxwXJgokx9MG8uGTGYkuB5xrwzFDK2KtjDY4pEyR9hWLFL4MeKu/poUGQY6ZkobtuqDeQ97Cma8SAeGEGCa8E8KnuHxKSWW/MSl0IotDDPJrvcp2EoQhZ8Qi3EdDVFugaVSbv4+YZ9IP965876ByGQhtnZz3MDxC3hEo0sCppemr0M00X5jsxqp+3jyVffUogddYM78sAOqY7zuSe8qYMLw7HdTihAsm1rq7oe4LpoLsOxi+lwO8a6qgVz/ywwc/pCsI4DT6Og1+xaCYOHspkO//fbTVy0hreoVXF/j7o5LXww+YR07umOGfu2NKHhRX4zdHqlGVKsxD/BSTm/Eu6B7ujLW0stzARBXiTPUsrVycPFMaiNAq/chXP79kay856PDUteoGQIfLkuDePdtoHb4yRk7dRQ5NKgJLZxtmXfemxBgOeAlHtO2rwl2IQlfN1fgjSSI+C62hAlNZMn3VmAu0CKhKbBEt4RcRm+DL0s9OLS6HpRu3966el33NzL56bjkGFP2v4FqCe8BhtlyVojrDX5U7Gc2wpmTd/HXTv9fSop0nE07QIw9iINnn1Q5g2BdsWVu67gug4GklgfYKqNH08DN8WzqHmTG71+wZQj1uqrwflROJpZiQFiU16yEBRkTO7pMQ5flL0XpfHQNvZJwrvlepQ5RjvWZc4SmGAXmB0bcK6gsR9niUpsO1QG7APDL0UeUBPTwsxwMWJjD/lJU/BO3qEQDvP1PQQUlmG4uvAaagNfZjiAkQIM3SSwUIVBjJqbAidAVo7mBQvco4EdrpDi23fNPl6XJpvsPhhMxHHl4SbC8N5Tf3rE1YGk5gI/6IclYeyrkRpMyGoy1+mWcvPkahN25joGLOV3liR3q8QrHgH6v/vpcHfeBzIle3gfP/KGsCPrhdtiMMOZiFFFqVeKDqktAXcCh85ZoqT8AuDCeCYu6qLOx2U2VnNMS+knc/zM0USMcm/AXAwnCZkEjxjbl8Evig9hFVhAb3hx049pXt67kBOqtwlAn+8Vcf09FTwJn9/sUneWJzjp92daN+lQShwFYAo+gqFbdCwXhwn2M9NznfUA+JSbVrh0zILKwm5DzbmSqx+vJBsRtDXVVy+0OiQIJUDfTsdbGM2h6roMFCEUKHO720rR5b1yMwgRAkN/ieHvQhaTr5GSz/SyDijuO0vSJprvDx6TIs24QY91Nulab+OZKXK5L4RARvO5vzEtpVlQ3StoJZ7bbPwtonwFxu5L/kpVSHzJICt8LoJydpNOGF/TIpHzQyv42r/XDbDBorlh+moY9gokZeNwF3jAdDIMa3gFJIPgabWhIwBL2vCy32angsvZn8fufF2pCfaUSrEGG9Um/PJDWu5Ru4vw1QI7VcEr1fPxLY91nZHAeKsV9fUdIFUFjA4PzFRCQP2s1e6ULvGgukt1dnt29GTQKddMnPe9YuZx0FamWG6fuH/y7bf8nunAFGxdEhoNQ9taPmLBeJMnyYBHxI8GXaOoUm2TbbdcXzIQlyX483GaA893d2JRDU3YYVqlkfF8V2S69V0+oy4Xs53OSM/ImM7MWMzZrsxSXPXrtdsBh8HlJ4beLpdalZyMThoRWqW+DWFxwkdlipfZ0d3F6uIqvq64jGFfSrIt/4h6aEsZ80PVhIzonFdOIEopQ9vD1SDCWFM/SgffxT5EwZkCkqQhsOQLBhL0fFcjSKYgvSGSC+/Zu0IOCxz0UUy7fyHVIOL8PNBmV6InosMkTucjNTWYDf+i83jas6XZgjMk+6eD18SD14Y82N1AIaUsXcqTypWlPG3DJ8VRW3JQA/atu9qS2tLuA/lmMGyU22WM7y94J1mj0APcrB8uMSqSRheJGChVtgZe4tddKpU2cAVgRNVBH9v+IH13eAAAx6AD0IQaW+UXB8ulvnxVhlfNtJx1+mfzjaD5zOel2SohLJGZEY+Ocbb5jRhWnZwnqr1ug8T7bmMYUFuOcxuAhY26/vptt3Cak9qYP9aQ82vUb3cBBH6Y5V9dZebjNCAV+4EZdTJtN5yeNeDhy5JUuCG8rcl3pUw1u2btE4IO+6dGvWARAAlGsZEM/VRQtanNnB02S512H17CU2DiTOrQ7oA0I+Vihl/5kDzD9GKCMVgJilr4ej+O+w2RgpXhlJDs/4ciVxzvMH/sA57uS85fdEm+QKTWlrOe1iuEz3WIap2SyTkKeXKbMcG3jnJp74L5kJkpW9VWQVKsSDdV8Y+fQP83I2z2rCbWM2I8+Bxf9z2bORYSdXhQ6s2XEw2G4C+Xj6bunxzpMftX9I6gWNqy3Ir/7rjDZHsJGGLtB79hk6QEbLYcdBK8RdwtuvCpNRrg8wfRvi6mf5dqs+6Bakc9zq0evBASJKHtAYYOCc7RFuD3oVJBrazJCAR9yPA3CkrPdAn+/T6bQCSV+KI0/FQIUaFRZ22xNn9/SzPc7rCG2b4YG/apQhrDUG4GRHMBnvKBwEGzzscIWcafHnXqXMxKYq1yf9uiAXczbdpHhAUr8ETA3LxgHhHz8rIqTzPENRU2Qrk8H2B3+qWKrn2xaRm/wRgFOo23d//BvC60SvMbXVGt9Np3vYEDHkYbLGX9wp/bzW6a2S00rf+ZT9Q95yGw64KEnAR9jvwb+l4Yx4hY4cwWsNq51zk/fvB4NM5xtCn1+77W1T1b32zSePM8nQQTxNfwRUCND6hvPAlhZTxstrft4WI9kYfazcjBog2sRZHo8Vqes6VLP33QBRET2pNf95lkQSMa5SFQCHOgUtNLJW6xE0AYDhhICf7laTeQk13GV7Xa9L4aRfT2xSsBolVVlvNnHjIZ6/dQ3QDLhIagvKoomRMscYUtTosCjG3RJVLQngyu6a9Ye2oFzY1Dia1HEsdpM1Ra0rM1fyeJToAdHiG8OgrJPp+eBrLZ7jKcBfL5J0K9NsBaqoJfaJgJ0+e9GW9BLyZBWpZgnh65NmKUsJ/laowf7IlY6cA+WVgjcsMhmOnfpuNqiW+W6fh9fhXZXHZHErT9hSYP5WSEycJDC8Ep/zlKRVEGfx18ed2GNcVbLdV/JL3OPJ8oP5dmozyha12yB7ncFXyZ4jZzlMw8TZcb7uM01gtMxm8gRDkYk8KXCj6pgM5N8/8JqdRAQXT3IECNCEOwVI+1dYnPNsPO5bqf3Hce2TP/r7+W85xpvIm0Sxfzb+1Vqi265Hx4lB6yCa5NerFtaFlLBVKzXuZaWykyGA/21t8gDmxMax7GcX/mGzfec1U1TPepLKkPJdGaSMf7Rf+UhXVtI6BCxx8EKtvYFE1Pi3RuNHRbZ3GpPGXPWj1H6YijPNh0r1kHwaf/1n1YnL4j6ayCfvhrXgpSmBII1TKHm2lZK+2WYosTVERGeG6mtU8d+qMYAsbxgZoHYk6aMLCtiRJfGDTS3i5Y54evNFn+s16PXA5AQ/IPCWRrD0/v2+Nsg5XdRTVFuUGWSl6d+gMT4QTH5gWV7Z+joNR2HtX93h2/eBhUAtgxooCT0ayeTrhxr0fBksgO75dESCw0RbWvIu/V16+/0GwnFLvGAEf7WpZFrKdTePG5UXDBY+rGeYJPWzgMdisH0gzI7fwkcVTM4e7KMrmVZB94e6fxn1N8OjUcO5lKIf9/kTs8alSgVsIB+pfiCSabMEi82nKN/M327TCJ2pNvIVvOn8KkG66e8rh3vnsbucVJLXPEl5A6hLdvqD/LO3aDn/+2V9GkpFtmNewMwPIYIUuGdFMF7LdsrpPNOdWHRwnw0ETE4tioljAoIRRPm6sjnP27Bqt1/96FuO+lmgEkZY+zjh3wWOiIq/3ySNZg7KmuimUOsBaGrbR3UlHPCLkcGPwObWyY2Ynp7sWEYhI0eMYqc2owRt9lrT44asBhu7D1Kw85FRc9aVh0Fc3B7+IBc16KHPuOFUgqZiiqr5/Usx/3Ai6Ym6PM8ouXUgjcVUNMkmg8owTWJ9XintCw66/22q0zreHcPXFOXrjEPzMZysTnHokHjLd2S/nh+HQ9mqSKGJjJ27dJiA6FW5dAIHp6D09FAoI+4tJmmGkVH88429pGOuzeCREqz+/mht/ul/SMG6pUAs5wHNOJ8hcziPbQNRSyaRmU3jywhEQiIx69mLpoBdGXwsnqc2p72sfVXh7FcCZW9uIPqXj1eEUF23BReaci7I0fSRwNKU0CHQyV7v9OgYIHWTO73sMY1MU+WEr1FQYrSNu7gkA7WDiVmnTYmzghYlHpflJb9vBQQeqoYpeADQSrO4J7yki2YOPRQVlR7oUVvD9ZUM3FWkTSvnMEeDBAcIdBBkfa3ydHTRl4XS6enLiF2VtzBDaKwioEeivm+U9tzYjr8rlWqmKSfxEeuxAeS3ZdEJCmqv9/hpadtyvM0YIftjnuGeRDuQown/bg+wIJQWKubxF6eNyJFzGVTcolCVV6EbPdsLyWqt7K5bZYjTzB5Tta/9Awv4BqvLJaj3QLsLzHvhHZoO09PWP/HgyeEgAnH4m7hRItiqi9mvkSrQb4KqInYVzZ0jpmnE3rHk9ThEAD0tiPlY33Hpm/2dnlccl3S9tdL1olNKJGTfgHXzPn6j/MbUqqbT1jv54RlS+fy3DuqQ4jwWJ91f4qF18UnKBo65/+DBA/BHQmWI5X3jdyOAN0PB1LwvWqX/ajU+g5ZNcUpu2yvYYM4VZY2HQr4Ejtr0e0kfMGMRzAPTNkOvCPkI/pxwpFgt09B2iuY6fb4q9bst3FutYwkRKWHLJ3SHl/9m/3tdNWTNu9BE92fL6078TXV0JeuWzgHFfUSygfTF6NUmTw1Vv9Jj6lrFWxxt+GWcTk/HbKuf1oDSAGQWuKSVnoRHu+isLA2DjJ51/lxjEfEchpAWBhasgZltRznO5N7WgfAkXtfCFeL+XUb3V/JPXLwSbqR87nkiNNHzSCbNhz47DppgZixJLmmQPpOoeqE7JkLaNZGS1a8Rz4duULyzLoPEFkhn9TjVKYB8dmoYuMVtuibEdi8jHOSkO0YLwclJUOargrbe/tmdfP7pAEWgb8wOkoiGz2SNJRtrklr8cVbgesvOqMTWBdO6ra5PjswXD+WemZznYID5gLmJ8XTk4yYipxxypq0bnRlCnt7v0niVEEnt4vX93KpAnJqJyXuTwoIMrsMVhw/sDYTa2AS+pccBegRAZ0VSPol+jzmeh5Gb4IbJewckdJWhvs1Ethhe8wYV7jTMboi7yHK0WnGSb5/cAeOpuTSuIq+5DWVqvEteb3Sh3ufRsd27xS6UdR4BJrcP+Qn4oY0PXVoKRqC9Ml92LXhY5WHNfHRjPfQ3URO1sf+W5JAkvMAd+Ig10SBCDF2EY0gQPsReODWPT27I5izmlqFCkWBoeZPJzBEDF0CEMf06sYUz6NohZk/N9VandKmNDKvQzGzz9HmbpHJxVWoihlVClhfA8Px9/hQ2iAGcZ3/L8ZcCvhxZDVzgDW715v9w2GytvyGWt/gNpOZ4voa8w+uhdEsl7IIaWGXJBCY5qBZA6etAQpMfGv2v4MefvHG4Li1Xd8ZBf5pgQRWCk/MQ/DGZm4t2Flk+CqPQwybi4OnysQCBKufBOSGP1+zHuIi+i6M5Mo2GL4elFVaeJhlp1HaPB5NCEMzNh7eD2mrGyWXds51XDkRsiEnyFZ14MmwqAs7fLqYrJC91hRqCzwkragGLRPGwyzL2nEFijgJOD7yHMwhkbaNc7/9o1oYyAIZAfkCt03HgWKLejY+MjvXds06GyARVYiCYCCczHCiJBjmHAEs4NGFeQwAS8Tqf83YzMQhi2d5cu8a8LXQvyJ982pEFgn6amhJujwpoGhW7W9Yyi8aRHol+SAeL6oGQe0oIIsm5bCzx0R8VxEidh2gV3iOuaTv3FxYVHM97KO9vFkty9JH+d7GoWqofgVNsFBzuBdv+Rv3aGp0nhHqJyo6LO1B9FSnWJehSTf3Wmn2JAlZEKEquBjhHPnyiDFw9U+xLCkk+hwhHZ77GwYkCLdMfBsCHUuOUWfFEJz8rJ3wgiyFkUfQHv0/4SKtNniKCmNPAlreTJdMSh/LmNmkiP4kG25JXkDeJjV8ZpagB95eWOh/GCdbSqt2BgRfG0dW+tgW2M8QZuHHA87d5Y8MHgKf89mYUX8ef/CPDhpqBn9CPpNLR1S4h935oi30Tuss7l5H6p+LCwRoUlGH+KCcYCWuxt7ZaaUtWlDZ6KnUKoKwsr3a4pdCb4fZVb79dpkfD1twBhL1G1zRcakMqXXehKJhntslQYE6slKsAQ/f3OwskrGRIQPhdJ1XWBP475Vn5H2SmHyFx0s+1cTLvyX5PnQAM+uC6Rxa8YfyMiT44ZL3YVkcHjkIuc0sH6Q5hVOpVhXf4U55d0pojiw2lDzQ5/vC+s9dN4DdK0Qp22cDj+vTrRu5FqxFzp9IoTmH+FYkXIy0sOoP0XSX+JBDwYxXs94CwchkNa7AvQ8JKQTZ37ZutukzgOpC4qd+VK4l55rEztwj2DqYI4Bzbw8MYSLwijp+Eb/10vBDeoFaQcjlV8CFr3+YxCBIq6i7tXaZBkPJp9cBsVf30CWPWuPJILGJGhLYj9pA1BCOR/tm/XijV8YnQURXlzCptrtrv8NiUHNaC1R8rXGKFfUrbPvZGdRyr6U9CN//19Jdp4Bbl5JwANzaujc6wI0uQ1uknTugDj6xNbR3YfDCxnIf+UWzbui+rkwHs42jlXS2WrfIrMbA7dqwyH2opIXfcTpqnN6r9F4Hm95A6wdh16tljYz7gJdoAj5NTAAwiCPY+vNCSEJ0vjRjfw+3WvRbifpSOiBq2bUzcVOXI0Vs/PKz9/CtBkxzUmT5v0j8Okmz70grBmJ0jSH+Za+hM8R6gIwTS8lCGfBH0N2dA6QkXdATqwZEIQcsyF+mp0cENpQIfcyFWk6BY3S2SmEVjAaUTCOjKtKrxIPmJbQdDmS7c9lmg68GOaJ4RudjeSCw4H8T9HDO4PX9DvsNOpz/W08YLBl5Up2TSeg3NW80Ki1+kKsSQe/ZnCB5EA/Nz2NKe+vB6ohPT9YGYHQDIiUVbzdNrgkwr3gKFyGRCT8/TsRfv89IrfxsKdsOP9zqip2c81URhLncXP8woDNjmK/H+o59/u28W+k6+mZXriLxLkupHMBidCSihyXHiBsCD+VG7RDoAAosGtioUCZ74y2Dr69WiyVIzMj9pCWtPrPaFkLWeVnk2GP2AcVoSkaYbNwdl13np/rNDidnOzPN5NTgDcR4oY1QACeQ5XeRy5DCXRPnVsT/53v/9H3oJR73IT7zm6mSLn+PzD17yju1j/p3W2zw1Fe6V5zm9XxYOfo0gtnbPxw2V7iyOLu1TLMl3iLAMQ/VHuEw1mu/GvodJjkmliyMURM0WlUyRFHNzxUMnC6fLoLxV7dkH/vvdoNU7tt2d8nsyYziXi+wyMvbHRSYxi1jUZFaeCLSOp38guzuTZVf07CvlEGxADose5YcYCOpKeluSKmZ04Ml4Z+tMRVLp3pp9dVVVsiur7AgIxJwVDAkp805nta/0COgxCvBJBCr/whSIvkljJhP01nJPUw54VkQlAr2Zrg8Idgsg1SB1KJEFgillAYNPiS1uoJqA0nShkoHgk5s5eO7k0wC5D7p5PP7dhfJ6TbuuQpWLJL29DeW0O1ENyYMS7qDqAACHhsGPhQ+tZ15tHPfzdP88o3QV7ykV+nTHBHw87pBsPl+e6XXNY9sJURGLG3BtWoJJ7i3uGpBton/6x4UsPQq+qAvxaiPsPJ3IhFIECpoGhB6K5VPEV+UxPgtEzp8MPKwqDZJN2DHV96LOfbW5DkFu1Rb9F58SKW0Y+hPbkDrv46ZZrQUz+epZdg00vyo+rzxgvfWHHAZLr8YxKSDTVqtsQk2SfmcqHkf9bltEQjQooLDeO2x+odFPBPXJa0/HhhTbG2eF8VgiOakzvNLrCzjAIaZzpPLzwNj2UW8SwVrSjO4MIDf+FYfCTz2zZkVqbM/qmCb8WVpMd3Ka4mF3W2KIk2BDKWOBj+hBnSA04uhVfUo4YRABqVGBoFc7ZpD8eUsMwAk/iiKmeE6lkN6QLXU8JKz0xV2QEvR6N7R4FeFPkxIfyzT2/vGZXp5B/1XcZKNcjT25E4z1EBx/PAG7hmHQ+kkNlweHI8BuVKhfIq+1KhoTBYGUuS+iJhwUJe1af5YsQtCtq3A95J4tTueGK7eo3XGgYGppCyc1rjup2nffAOJL4enl4js/G86CrstUXREdh7s4ycv5iJlRr//WSXR7CEupoAMn5aqKAofBiqtcFEAoNfJxcoHBVqxK+auFFfspefxICOz4g1cdvknumSP7FZBlcbiFYmbuGn351v4bPB+oZBbBMoI47zer+LdIt1l/3zHP1oKvTP6QlC5SCKrYyPlVggdINiS4UweEpLbysxsk6rAYgAAAAA=="


def gh_get(url: str):
    headers = {
        "User-Agent": "CatEacc-Stats-Card",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_stats(username: str):
    stars = 0
    page = 1
    while True:
        repos = gh_get(f"https://api.github.com/users/{username}/repos?per_page=100&type=owner&page={page}")
        if not repos:
            break
        stars += sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
        if len(repos) < 100:
            break
        page += 1

    commits = gh_get(f"https://api.github.com/search/commits?q=author:{username}").get("total_count", 0)
    prs = gh_get(f"https://api.github.com/search/issues?q=author:{username}+type:pr").get("total_count", 0)
    issues = gh_get(f"https://api.github.com/search/issues?q=author:{username}+type:issue").get("total_count", 0)
    return stars, commits, prs, issues


def exp_cdf(x: float) -> float:
    return 1.0 - (2.0 ** (-x))


def log_normal_cdf(x: float) -> float:
    return x / (1.0 + x)


def calc_rank(stars: int, commits: int, prs: int, issues: int):
    # Compatible with github-readme-stats rank curve
    rank = 1.0 - (
        2.0 * exp_cdf(commits / 250.0)
        + 3.0 * exp_cdf(prs / 50.0)
        + 1.0 * exp_cdf(issues / 25.0)
        + 4.0 * log_normal_cdf(stars / 50.0)
    ) / 10.0
    pct = max(1.0, min(99.0, rank * 100.0))
    thresholds = [
        (1, "S"), (12.5, "A+"), (25, "A"), (37.5, "A-"),
        (50, "B+"), (62.5, "B"), (75, "B-"), (87.5, "C+"), (100, "C"),
    ]
    grade = "C"
    for t, label in thresholds:
        if pct <= t:
            grade = label
            break
    progress = max(0.18, min(0.96, 1.0 - pct / 100.0))
    return grade, progress


def fmt_num(n: int) -> str:
    if n >= 10000:
        return f"{n / 1000:.1f}k"
    return f"{n:,}"


def render_svg(stars: int, commits: int, prs: int, issues: int) -> str:
    grade, progress = calc_rank(stars, commits, prs, issues)
    circumference = 2.0 * math.pi * 38.0
    dash = round(circumference * progress, 1)
    circ_int = int(math.ceil(circumference))

    return f"""<svg width="580" height="215" viewBox="0 0 580 215" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="card-clip">
      <rect x="0.75" y="0.75" width="578.5" height="213.5" rx="14" />
    </clipPath>
    <linearGradient id="border-grad" x1="0" y1="0" x2="580" y2="215" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f5d4" stop-opacity="0.75" />
      <stop offset="35%" stop-color="#9b5de5" stop-opacity="0.7" />
      <stop offset="70%" stop-color="#f15bb5" stop-opacity="0.8" />
      <stop offset="100%" stop-color="#ff9f1c" stop-opacity="0.7" />
    </linearGradient>
    <linearGradient id="title-grad" x1="26" y1="0" x2="260" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f5d4" />
      <stop offset="35%" stop-color="#00bbf9" />
      <stop offset="70%" stop-color="#f15bb5" />
      <stop offset="100%" stop-color="#ff9f1c" />
    </linearGradient>
    <linearGradient id="ring-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00f5d4" />
      <stop offset="50%" stop-color="#f15bb5" />
      <stop offset="100%" stop-color="#ff9f1c" />
    </linearGradient>
    <linearGradient id="left-fade" x1="355" y1="0" x2="455" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#05070b" stop-opacity="1" />
      <stop offset="55%" stop-color="#05070b" stop-opacity="0.45" />
      <stop offset="100%" stop-color="#05070b" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="ambient-glow" cx="15%" cy="15%" r="60%">
      <stop offset="0%" stop-color="#9b5de5" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#05070b" stop-opacity="0" />
    </radialGradient>
  </defs>

  <g clip-path="url(#card-clip)">
    <rect width="580" height="215" fill="#05070b" />
    <rect width="580" height="215" fill="url(#ambient-glow)" />

    <image href="data:image/webp;base64,{BG_WEBP_B64}" x="382" y="0" width="198" height="233" preserveAspectRatio="xMidYMin slice" opacity="0.95" />
    <rect x="355" y="0" width="110" height="215" fill="url(#left-fade)" />

    <text x="28" y="42" fill="#f8fafc" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, 'Microsoft YaHei', sans-serif" font-size="18.5" font-weight="700" letter-spacing="0.2">猫e/acc's GitHub Stats</text>
    <rect x="28" y="53" width="215" height="2" rx="1" fill="url(#title-grad)" />

    <g font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif" font-size="13.5">
      <path d="M36 74.5l1.9 3.85 4.25.62-3.07 3 .72 4.23L36 84.2l-3.8 2 .72-4.23-3.07-3 4.25-.62L36 74.5z" stroke="#00f5d4" stroke-width="1.35" stroke-linejoin="round" fill="none"/>
      <text x="51" y="85" fill="#cbd5e1" font-weight="500">Total Stars Earned:</text>
      <text x="235" y="85" fill="#ffffff" font-weight="700" text-anchor="end">{fmt_num(stars)}</text>

      <circle cx="36" cy="110" r="5.5" stroke="#00bbf9" stroke-width="1.35" fill="none"/>
      <path d="M36 107.2v3l2 1.2" stroke="#00bbf9" stroke-width="1.35" stroke-linecap="round"/>
      <text x="51" y="114.5" fill="#cbd5e1" font-weight="500">Total Commits:</text>
      <text x="235" y="114.5" fill="#ffffff" font-weight="700" text-anchor="end">{fmt_num(commits)}</text>

      <circle cx="33.5" cy="136.5" r="2" stroke="#f15bb5" stroke-width="1.35" fill="none"/>
      <circle cx="33.5" cy="144.5" r="2" stroke="#f15bb5" stroke-width="1.35" fill="none"/>
      <circle cx="39.5" cy="144.5" r="2" stroke="#f15bb5" stroke-width="1.35" fill="none"/>
      <path d="M33.5 138.5v4M39.5 142.5v-3.5a2 2 0 00-2-2h-1.5" stroke="#f15bb5" stroke-width="1.35" stroke-linecap="round"/>
      <text x="51" y="144" fill="#cbd5e1" font-weight="500">Total PRs:</text>
      <text x="235" y="144" fill="#ffffff" font-weight="700" text-anchor="end">{fmt_num(prs)}</text>

      <circle cx="36" cy="169" r="5.5" stroke="#ff9f1c" stroke-width="1.35" fill="none"/>
      <path d="M36 166.3v3M36 171.7h.01" stroke="#ff9f1c" stroke-width="1.5" stroke-linecap="round"/>
      <text x="51" y="173.5" fill="#cbd5e1" font-weight="500">Total Issues:</text>
      <text x="235" y="173.5" fill="#ffffff" font-weight="700" text-anchor="end">{fmt_num(issues)}</text>
    </g>

    <g transform="translate(318, 114)">
      <circle r="38" fill="rgba(10,14,22,0.55)" stroke="rgba(255,255,255,0.12)" stroke-width="5.5" />
      <circle r="38" fill="none" stroke="url(#ring-grad)" stroke-width="5.5" stroke-linecap="round"
        stroke-dasharray="{dash} {circ_int}" transform="rotate(-90)" />
      <text x="0" y="7" fill="#ffffff" font-family="'Segoe UI', -apple-system, sans-serif" font-size="22" font-weight="800" text-anchor="middle">{grade}</text>
    </g>

    <text x="28" y="198" fill="#64748b" font-family="ui-monospace, Consolas, monospace" font-size="10.5">CatEacc · Auto-synced via GitHub Actions</text>
  </g>

  <rect x="0.75" y="0.75" width="578.5" height="213.5" rx="14" stroke="url(#border-grad)" stroke-width="1.5" fill="none" />
</svg>
"""


def main():
    stars, commits, prs, issues = fetch_stats(USERNAME)
    svg = render_svg(stars, commits, prs, issues)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}: stars={stars}, commits={commits}, prs={prs}, issues={issues}")


if __name__ == "__main__":
    main()
