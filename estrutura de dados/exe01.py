def findMaxValue(list = []):
    return max(list)

def findMinValue(list = []):
    return min(list)

def media(list = []):
    return sum(list) / len(list)

def fetchMaxMinAndMediaValueOfList(list = []):
    print(f'max value of list: {findMaxValue(list)}')
    print(f'min value of list: {findMinValue(list)}')
    print(f'media: {media(list)}')

if(__name__ == '__main__'):
    list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    fetchMaxMinAndMediaValueOfList(list)
