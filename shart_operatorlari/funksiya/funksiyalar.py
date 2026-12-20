def chegirma_hisobla(narx, chegirma):
    chegirma_miqdori = narx * chegirma/100
    yakuniy_narx = narx -chegirma_miqdori
    return yakuniy_narx

yakuniy_narx = chegirma_hisobla(1000,23)
print("yakuniy_narx:",yakuniy_narx)