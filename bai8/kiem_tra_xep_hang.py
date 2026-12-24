
def check_ranking(ranking):
    """Kiểm tra thứ tự giá tăng dần, cùng giá thì giờ sớm trước."""
    for k in range(len(ranking) - 1):
        a = ranking[k]
        b = ranking[k + 1]

        if (a[1], a[0]) > (b[1], b[0]):
            return "Sai ở vị trí %d: %s đứng trước %s" % (
                k + 1, a[2], b[2]
            )

    return "Đúng thứ tự"
