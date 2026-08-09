def f(x):
    return x**2 - 4

def bisection(f, a, b, tol=1e-6, max_iter=100):
    # ตรวจสอบว่าช่วง [a, b] มีรากอยู่จริงหรือไม่ (f(a) และ f(b) ต้องมีเครื่องหมายต่างกัน)
    if f(a) * f(b) >= 0:
        print("ไม่สามารถหาคำตอบได้ กรุณาเลือกช่วง [a, b] ใหม่ (f(a) และ f(b) ต้องมีเครื่องหมายต่างกัน)")
        return None

    print(f"{'รอบที่':<8}{'a':<12}{'b':<12}{'mid':<12}{'f(mid)':<12}")
    print("-" * 56)

    iter_count = 0
    while (b - a) / 2 > tol and iter_count < max_iter:
        mid = (a + b) / 2
        fmid = f(mid)

        print(f"{iter_count:<8}{a:<12.6f}{b:<12.6f}{mid:<12.6f}{fmid:<12.6f}")

        if fmid == 0:
            break
        elif f(a) * fmid < 0:
            b = mid
        else:
            a = mid

        iter_count += 1

    root = (a + b) / 2
    return root


# ---------- ส่วนหลักของโปรแกรม ----------
if __name__ == "__main__":
    a = 0      # ขอบเขตล่าง
    b = 5      # ขอบเขตบน
    tolerance = 1e-6

    root = bisection(f, a, b, tolerance)

    if root is not None:
        print("-" * 56)
        print(f"ค่ารากของสมการ (root) ≈ {root:.6f}")
        print(f"ตรวจสอบ f({root:.6f}) = {f(root):.8f}")
