def solve_optimized(file_path):
    start = 50
    count = 0
    
    # 直接打开文件进行迭代，不使用 readlines() 把所有内容读入内存
    # 这样可以一行一行处理，极其节省内存 (Space: O(1))
    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if not line: continue
            
            letter = line[0]
            number = int(line[1:])
            
            # 1. 每一整圈(100步)必然经过一次0
            count += number // 100
            
            # 2. 处理剩下的不足一圈的步数
            remainder = number % 100
            
            if remainder == 0:
                continue # 如果刚好整圈，没有额外移动，直接跳过
            
            if letter == 'R':
                # 向右转：如果 当前位置 + 步数 超过或等于 100，说明跨越了 0
                # 例如：start=90, R15 -> 90+15=105 >= 100 -> 经过 0
                if start + remainder >= 100:
                    count += 1
                start = (start + remainder) % 100
                
            elif letter == 'L':
                # 向左转：如果 当前位置不为0，且步数足以减到0
                # 例如：start=5, L5 -> 减到0 -> 算1次
                # 例如：start=5, L10 -> 减到-5(即95) -> 跨过0，算1次
                # 边界情况：如果 start=0，L5 -> 变成95，并没有“再次”指向0，不算
                if start != 0 and remainder >= start:
                    count += 1
                start = (start - remainder) % 100

    return count

if __name__ == "__main__":
    result = solve_optimized('sample_input.txt')
    print({result})