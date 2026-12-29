class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        # 1. Calcola il segno una volta sola all'inizio
        negativo = (divisor < 0) != (dividend < 0)
        
        num = abs(dividend)
        div = abs(divisor)
        i = 0
        
        # 2. Sottrazioni raddoppiate
        while num >= div:
            temp = div
            multiplo = 1
            
            # Finché il doppio di temp entra in num, raddoppia entrambi
            while num >= temp + temp:
                temp += temp
                multiplo += multiplo
                
            num -= temp
            i += multiplo

        # 3. Applica il segno
        if negativo:
            i = -i

        # 4. Il tuo controllo del range (perfetto!)
        MAX_INT = 2147483647
        MIN_INT = -2147483648

        if i > MAX_INT:
            return MAX_INT
        if i < MIN_INT:
            return MIN_INT

        return i