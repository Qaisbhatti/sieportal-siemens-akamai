import json
import requests

cookies = {
    'idp_login_query_param': 'display=sup social-off',
    'AMCV_EFB35E09512D2A530A490D4D%40AdobeOrg': '1585540135%7CMCMID%7C20519245556790752729180677874438288351%7CvVersion%7C4.4.0',
    '_evga_7af4': '{%22uuid%22:%221afa8f05f2f2443b%22}',
    '_sfid_baec': '{%22anonymousId%22:%221afa8f05f2f2443b%22%2C%22consents%22:[]}',
    '_gcl_au': '1.1.1571667764.1763025719',
    'SiePortal': 'navigation',
    's_cc': 'true',
    'sieportal.chatbotSync': '%7B%22en%22%3A%7B%22startChat%22%3A0%2C%22closeChat%22%3A0%7D%7D',
    'ste_vi': 'vi_fv%3A1763025718789%7Cvi%3A5f258c176de7f6808247b0db598cfca4',
    'ak_bmsc': '13A616DCD2E4361C7290B4ECED8239E6~000000000000000000000000000000~YAAQBpfYF/8IlDOaAQAALVX1fB1Trzss1Ehcclb7NclRP41/dMXVgEqHmZITwjZeJfWVhNYX/xGrUcESsmckce8P8d19hEEyqiP/EH3yndKWoryHn8jZulYGZoAV500hKdkqALKHTyJYspNAO2UY3PoxjRGDu6d5pRO7Vxqx1Pgo4NiGKJt3nRoDpySttXllt0gaHoYyz0RTunTMxYxbCrABmuG5kWuZHwDpceJGDsBHCdRW7qhuSyaFfJGLv9iTU5BE/OaKerAETy0B2kHVbJFJFisz3GQf7nifNgEuhL/8D9J6ti0jATiEqPYSWL9auHE9orwdnr266t4nnhUTGkwWcFcJS542qeUJ0Hbcaej4CE60MWfuHtk7YJSAZMnhhjuwNSD0+RSK8VhtMQ==',
    'ADRUM': 's~1763035356728&r~aHR0cHMlM0ElMkYlMkZzaWVwb3J0YWwuc2llbWVucy5jb20lMkZlbi1jYSUyRnByb2R1Y3RzLXNlcnZpY2VzJTJGZGV0YWlsJTJGNkJLMTYzOC0wWEE1MC0wQUEwJTNGaGFzaCUzRDEzMzE4OTU0OTM=',
    'SameSite': 'None',
    'ADRUM_BTn': 'R%3A96%7Cn%3Asiemens_2dc73a6e-6c5d-4419-9ee0-5d8430536adb',
    'ste_p': 'fv%3A1763025740421%7Cvs%3A1763033932961%7Clv%3A1763035360888',
    '_pk_ses.6.6a99': '1',
    'ste_s': 'stc%3Aundefined%7Cste_ls%3A0000000000%7Ccdid%3Aisp%7Ccdind%3ABusiness%2520consulting%2520services%7Ccdsubind%3Aundefined%7Cs_plt%3A%257B%2522xp%253Aca%253Aen%252Fproducts-servic%252Fpdp%252F9mc0110-1eg00-0aa0%2522%253A%257B%2522pl%2522%253A1217%252C%2522dns%2522%253A0%252C%2522c%2522%253A0%252C%2522w%2522%253A397%252C%2522rv%2522%253A180%252C%2522dp%2522%253A596%252C%2522dcl%2522%253A121%252C%2522l%2522%253A9%252C%2522rdr%2522%253A0%257D%257D',
    'ste_cds': 'ppn%3Axp%253Aca%253Aen%252Fproducts-servic%252Fpdp%252F6bk1638-0xa50-0aa0%7Ccl%3An%252Fa%7Cscp%3An%252Fa%7Cscd%3An%252Fa%7Cscc%3An%252Fa%7Ccdiv%3An%252Fa',
    '_pk_id.6.6a99': '5f258c176de7f6808247b0db598cfca4.1763035361.',
    'ADRUM_BTa': 'R%3A96%7Cg%3Affcdd55e-a6a1-47c0-8221-f90aad33776f%7Cn%3Asiemens_2dc73a6e-6c5d-4419-9ee0-5d8430536adb',
    'ADRUM_BT1': 'R%3A96%7Ci%3A4745577%7Ce%3A34%7Ct%3A1763035382780',
    'ADRUM_BTg': 'R%3A96%7Cg%3A78ea87b1-ee5c-4cdd-93c3-e9ef6858182b',
    'ADRUM_BTs': 'R%3A96%7Cs%3Af',
    'bm_sv': '72FC1CCB33DC579527289A0D69B6F9AA~YAAQHZfYF8ykQ2CaAQAAkAQZfR0iMUlPIbyK0AobWsJmlcUd9eonDgCAssX+FDmYR1wue4ba9igWw03ZYB2BN82HYfkRWM/deLiJRpI9hw+lXtAfFgFiP5qGk+rUVngjmmVUeucLfnZ3xkMODLGxSdar7+JqBJLcDg30oX0Je4VwK+pRlbgUlxHr6FDSeghWXka0bHyQwczO9yGlRtSTeJ8nbsth5BNPxn9MfLgnKM48jovZH99bMjkT3n3y44tWZNc=~1',
}

headers = {
    'accept': 'application/json',
    'accept-language': 'en-US,en;q=0.9',
    'authorization': 'Bearer eyJhbGciOiJSUzI1NiIsImtpZCI6IjA4MkQ5OTlEQkM4MEUxN0FCNjdFMThGODg3QzE0OENBNzdGQTIwOTRSUzI1NiIsIng1dCI6IkNDMlpuYnlBNFhxMmZoajRoOEZJeW5mNklKUSIsInR5cCI6ImF0K2p3dCJ9.eyJpc3MiOiJodHRwczovL2F1dGguc2llcG9ydGFsLnNpZW1lbnMuY29tIiwibmJmIjoxNzYzMDM1MzgxLCJpYXQiOjE3NjMwMzUzODEsImV4cCI6MTc2MzAzODk4MSwiYXVkIjpbImNvY2twaXQiLCJjb25maWciLCJmaWxlc2VjdXJpdHljaGVjayIsIm1haW5uYXZpZ2F0aW9uIiwibWFsbCIsIm1hcmtldGluZyIsInF1aWNrbGlua3MiLCJyZWNlbnRseXZpZXdlZCIsInJlY29tbWVuZGF0aW9uIiwic2hvcnR1cmwiLCJzaW9zIiwidXNlcnByZWZlcmVuY2VzIiwid2VicmVnaXN0cnkiLCJodHRwczovL2F1dGguc2llcG9ydGFsLnNpZW1lbnMuY29tL3Jlc291cmNlcyJdLCJzY29wZSI6WyJjb2NrcGl0IiwiY29uZmlnIiwiZmlsZXNlY3VyaXR5Y2hlY2siLCJtYWlubmF2aWdhdGlvbiIsIm1hbGwiLCJtYXJrZXRpbmciLCJtdWxlc29mdCIsInF1aWNrbGlua3MiLCJyZWNlbnRseXZpZXdlZCIsInJlY29tbWVuZGF0aW9uIiwic2hvcnR1cmwiLCJzaW9zIiwidXNlcnByZWZlcmVuY2VzIiwid2VicmVnaXN0cnkiXSwiY2xpZW50X2lkIjoiU2llbWVucy5TaWVQb3J0YWwuVUkiLCJ1cm46b2lkOnNzbzpjcmVkIjoidWl1c2VyIiwicm9sZSI6InVzZXIiLCJqdGkiOiI1MzJDNDNBMDdGMkMzMTQ1NkU4MzE4RkY0OTUxQTdFNyJ9.Zbgo1FIDI8eJLMeMoFAIFfI8OkoV-oHGL77n-vNNkKALjbkuTs1pFE9ZxOQ5Hp6cGflhZfv4vgo-e1gYYXLLWUedu-kdJ_Af8OP_l7bXRngrS4BfDnLMXmzaDoVbRcOSgq6peyryrkE4ynI7z-rDWfNNzsq_wFoIlvZLVDPaIGx_tn7x8Lr5aP-mAyJiJ_LiZRCT1VHUCfLFYXBL3EvAIMrxBRBtnWGoirgPhkAw_4x6LDUVG2dwWJ-l0RshhvPIIhgb-FgKsf0NVOT-wfP8HFHT1Xgz0e4EpxqAaz_TyuuwDr29y-cVpaNUmRdrAKG6AEhL1_Rl8oyrgq5Oto30PpevF9_sejIxxpTSGHMV0YzNGvGaQ29y5pligP63Sf2YoPjpiWWBJAw2HDzoXl4TUAfUPxsas90yG8JypH1OpkN_gPpc46hUdIagVlA9iOqmwYE0GgRRaAPO9chrInSOd_DJU8Bp4ciFIossPh0nYzHZbwGDDWf3G7mQgi5j4dl9X4oeukeSlmfR6_weanCnUcqHCuJqBF-Rtej06nN9G-lYDpjOF4_PYzx4kkKPiuF32gtwjwsyeeRdrIWJkV9WZ6FYpONTJkVsAiXTZegyOwv6JsVJltjwk_SDIlRAy6khFth5XuwQL7Lwj3pWfuuNqMrWWRLERXu1xuMwmcdWaqc',
    'cache-control': 'no-cache',
    'content-type': 'application/json',
    'origin': 'https://sieportal.siemens.com',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://sieportal.siemens.com/en-ca/products-services/detail/6BK1638-0XA50-0AA0?tree=CatalogTree',
    'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    'x-correlation-id': '47ba64ea-2710-4a05-aaba-dfc3745429ef',
    # 'cookie': 'idp_login_query_param=display=sup social-off; AMCV_EFB35E09512D2A530A490D4D%40AdobeOrg=1585540135%7CMCMID%7C20519245556790752729180677874438288351%7CvVersion%7C4.4.0; _evga_7af4={%22uuid%22:%221afa8f05f2f2443b%22}; _sfid_baec={%22anonymousId%22:%221afa8f05f2f2443b%22%2C%22consents%22:[]}; _gcl_au=1.1.1571667764.1763025719; SiePortal=navigation; s_cc=true; sieportal.chatbotSync=%7B%22en%22%3A%7B%22startChat%22%3A0%2C%22closeChat%22%3A0%7D%7D; ste_vi=vi_fv%3A1763025718789%7Cvi%3A5f258c176de7f6808247b0db598cfca4; ak_bmsc=13A616DCD2E4361C7290B4ECED8239E6~000000000000000000000000000000~YAAQBpfYF/8IlDOaAQAALVX1fB1Trzss1Ehcclb7NclRP41/dMXVgEqHmZITwjZeJfWVhNYX/xGrUcESsmckce8P8d19hEEyqiP/EH3yndKWoryHn8jZulYGZoAV500hKdkqALKHTyJYspNAO2UY3PoxjRGDu6d5pRO7Vxqx1Pgo4NiGKJt3nRoDpySttXllt0gaHoYyz0RTunTMxYxbCrABmuG5kWuZHwDpceJGDsBHCdRW7qhuSyaFfJGLv9iTU5BE/OaKerAETy0B2kHVbJFJFisz3GQf7nifNgEuhL/8D9J6ti0jATiEqPYSWL9auHE9orwdnr266t4nnhUTGkwWcFcJS542qeUJ0Hbcaej4CE60MWfuHtk7YJSAZMnhhjuwNSD0+RSK8VhtMQ==; ADRUM=s~1763035356728&r~aHR0cHMlM0ElMkYlMkZzaWVwb3J0YWwuc2llbWVucy5jb20lMkZlbi1jYSUyRnByb2R1Y3RzLXNlcnZpY2VzJTJGZGV0YWlsJTJGNkJLMTYzOC0wWEE1MC0wQUEwJTNGaGFzaCUzRDEzMzE4OTU0OTM=; SameSite=None; ADRUM_BTn=R%3A96%7Cn%3Asiemens_2dc73a6e-6c5d-4419-9ee0-5d8430536adb; ste_p=fv%3A1763025740421%7Cvs%3A1763033932961%7Clv%3A1763035360888; _pk_ses.6.6a99=1; ste_s=stc%3Aundefined%7Cste_ls%3A0000000000%7Ccdid%3Aisp%7Ccdind%3ABusiness%2520consulting%2520services%7Ccdsubind%3Aundefined%7Cs_plt%3A%257B%2522xp%253Aca%253Aen%252Fproducts-servic%252Fpdp%252F9mc0110-1eg00-0aa0%2522%253A%257B%2522pl%2522%253A1217%252C%2522dns%2522%253A0%252C%2522c%2522%253A0%252C%2522w%2522%253A397%252C%2522rv%2522%253A180%252C%2522dp%2522%253A596%252C%2522dcl%2522%253A121%252C%2522l%2522%253A9%252C%2522rdr%2522%253A0%257D%257D; ste_cds=ppn%3Axp%253Aca%253Aen%252Fproducts-servic%252Fpdp%252F6bk1638-0xa50-0aa0%7Ccl%3An%252Fa%7Cscp%3An%252Fa%7Cscd%3An%252Fa%7Cscc%3An%252Fa%7Ccdiv%3An%252Fa; _pk_id.6.6a99=5f258c176de7f6808247b0db598cfca4.1763035361.; ADRUM_BTa=R%3A96%7Cg%3Affcdd55e-a6a1-47c0-8221-f90aad33776f%7Cn%3Asiemens_2dc73a6e-6c5d-4419-9ee0-5d8430536adb; ADRUM_BT1=R%3A96%7Ci%3A4745577%7Ce%3A34%7Ct%3A1763035382780; ADRUM_BTg=R%3A96%7Cg%3A78ea87b1-ee5c-4cdd-93c3-e9ef6858182b; ADRUM_BTs=R%3A96%7Cs%3Af; bm_sv=72FC1CCB33DC579527289A0D69B6F9AA~YAAQHZfYF8ykQ2CaAQAAkAQZfR0iMUlPIbyK0AobWsJmlcUd9eonDgCAssX+FDmYR1wue4ba9igWw03ZYB2BN82HYfkRWM/deLiJRpI9hw+lXtAfFgFiP5qGk+rUVngjmmVUeucLfnZ3xkMODLGxSdar7+JqBJLcDg30oX0Je4VwK+pRlbgUlxHr6FDSeghWXka0bHyQwczO9yGlRtSTeJ8nbsth5BNPxn9MfLgnKM48jovZH99bMjkT3n3y44tWZNc=~1',
}

json_data = {
    'countryCode': 'ca',
    'language': 'en',
    'products': [
        {
            'itemId': '1',
            'articleNumber': '6BK1638-0XA50-0AA0',
        },
    ],
    'currencyCode': 'CAD',
    'regionId': 'ca',
    'projectNumber': None,
}

response = requests.post(
    'https://sieportal.siemens.com/api/mall/ProductInformation/GetProductsAndPrices',
    cookies=cookies,
    headers=headers,
    json=json_data,
)

print(response)

with open("test_json.json", 'w', encoding='utf-8') as j:
    json.dump(json.loads(response.text), j, indent=4)