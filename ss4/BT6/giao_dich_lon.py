
def largest(transactions):
    # Số tiền lớn nhất trong list transactions. List rỗng: trả về None.
    if len(transactions) == 0:
        return None
    if len(transactions) == 1:
        return transactions[0]

    remaining_largest = largest(transactions[1:])

    if transactions[0] > remaining_largest:
        return transactions[0]
    return remaining_largest


june = [150000, 2500000, 49000, 1000000, 320000]
print("Giao dịch lớn nhất tháng 6:", largest(june))
print("Một giao dịch:", largest([75000]))
print("Tháng chưa có giao dịch:", largest([]))
growing = [10000 * k for k in range(1, 31)]
print("30 giao dịch tăng dần:", largest(growing))
print("Số giao dịch tháng 6 không đổi:", len(june))
