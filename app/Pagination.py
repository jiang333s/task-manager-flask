import math

from flask import current_app

'''
自定义分页
'''

def Pagination(page_num, totals):
    ret = {"prev_page": page_num - 1,
           "next_page": page_num + 1,
           "current_page": 0,
           "total_pages": 0,
           "max_page": 0,
           "page_size": current_app.config["PAGE_SIZE"],
           "totals": totals,
           "offset": 0,
           "page_range": None
           }

    ret["total_pages"] = math.ceil(totals / ret["page_size"])
    ret["max_page"] = ret["total_pages"]

    if page_num <= 1:
        page_num = 1
        ret["prev_page"] = 1
    if page_num >= ret["max_page"]:
        page_num = ret["max_page"]
        ret["next_page"] = ret["max_page"]

    ret["current_page"] = page_num

    if totals == 0:
        ret["offset"] = 0
    else:
        ret["offset"] = (ret["current_page"] - 1) * ret["page_size"]

    page_range = []
    for i in range(1, ret["max_page"] + 1):
        page_range.append(i)
    ret["page_range"] = page_range

    return ret
