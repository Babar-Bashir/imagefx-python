#!/usr/bin/env python3
"""Example 1: Generate and save images."""

import os
from imagefx import ImageFX

# Get cookie from environment variable
google_cookie = os.environ.get("GOOGLE_COOKIE","_ga=GA1.1.534936477.1765805174; EMAIL=%22babar.bashir92%40gmail.com%22; _ga_X5V89YHGSH=GS2.1.s1765971906$o1$g1$t1765971933$j33$l0$h0; __Host-next-auth.csrf-token=d292808cd947d286afc94f4c5aa25cfb4476199f8fe6f7a1c74cd37edee6307e%7C4e262d7c353d3224e1d0e5f6d37756a4534453a08e7664fbd89e7cc9d884e272; __Secure-next-auth.callback-url=https%3A%2F%2Flabs.google%2Ffx%2F; email=babar.bashir92%40gmail.com; __Secure-next-auth.session-token=eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..hz_cCqdxHXurwzdd.xyKpJ2n99Dk0fsnrfHr8zMeYo-DljL5sEAEKfm_krrmHn_XpLRsrVuDzXK82mqKpw7CT-oxirpDHanBWuLznYiPAAAldnOrfhnnw45qdSL5DY6dP3ZZ2ZDLCqRBMnvOyu5mPlJTptSbsVjjNvG5f8bSUkOLymTmFOAwEJwrZpaw29RoAJhCuYabkBDVrR72d-EtfRq9Hsz9V3DtArYoXWVxuvfQD8w77QCtHVgD2Y4qE6WEooELRUcx-gumy5Tjkd1H4oLN0b4viT5Kf4oFI9WgF4y5HZ2__f9k5G0s_gFow-_qc3I2LUWSFBaESbSNUF0FVqHnqAbne7c9eptArdgdf9lhCyzh1n3OyyX9SKrYnvdqPIx6_z2wImB5zulf-DMEs3LSNTFlcDLSxVDAse3BwdUVfMM5YAczttewJoyUGA8efsoU4x_LXBRRyU-pgvdKgomyfmEobHYEoH8uvKFokbu6-KavJYPBiuZQbq9ClK9IfHxuXQvw5t_hH5nq1NtoEiROl2h6CW60iliKfl9Z14PWzgGeZChaUo9t3teJNV3DX0rn8IJEc91YJGZ6McfGgRMJyEhsNflZdHu284aRbTKjtyjF_Ht9hN0rM8mnl32riH1DXc4QbaMBDtWEVqfg8nzmRb274LXvgga110mNv-WZJGi2sX5kWoTrgIQXFDgnxujbpaCSag_E_mb4wu3DO4ZvJRH341fnv74uDqfzpozs18CRuAJbaVPDCly5aC4c6e4e_xZ_KwjYlupqGG7292mHJ9dObsqXHVOZuJYWuwGFAwnKzliWm_dnoov356E7IvKDiYLcPEpP-wdl-15GBS48T9jyNZaUELTDAfvDK5rj3FRdW0UJC4DrDDBcir-SxNOdOd4ngDAtAZGNy3I6B5lKaQ-P9MqYTg23JrLenktibOp4CwkfnyXi9RBpO3pL_724t2EapfBmCgon2dFDyYvzW6zJYOloSgGRoSJSC6nNX95tWUKZOaETS2Q.A9jqm9cSP0DlIVT5DP-X4Q; _ga_X2GNH8R5NS=GS2.1.s1766640206$o11$g0$t1766640225$j41$l0$h135550271")
if not google_cookie:
    print("Cookie is missing :(")
    exit(1)

fx = ImageFX(google_cookie)
generated_images = fx.generate_image("A big black cockroach")

for image in generated_images:
    saved_path = image.save(".cache/")
    print(f"[+] Image saved at: {saved_path}")