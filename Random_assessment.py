from __future__ import annotations
from scipy.optimize import curve_fit
import numpy as np

_HAS_SCIPY = True


# Maximum Homopolymer Length (HP) / GC Contents 
def HP_GC(sequence: str, analysis_len: int | None = None, silent: bool = False):

    import numpy as np

    def GC_balance(base_seq: str) -> float:
        gc = sum(1 for b in base_seq if b in ("G", "C"))
        return gc / len(base_seq)

    def homo_len(s: str) -> int:
        if not s:
            return 0
        max_count = 1
        current = 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                current += 1
            else:
                if current > max_count:
                    max_count = current
                current = 1
        if current > max_count:
            max_count = current
        return max_count

    total_len_raw = len(sequence)

    if analysis_len is None:
        analysis_len = total_len_raw

    seq_for_analysis = sequence[:analysis_len]
    acgt_set = {'A','C','G','T','a','c','g','t'}
    seq_use = ''.join(ch.upper() for ch in seq_for_analysis if ch in acgt_set)

    HP = homo_len(seq_use)
    GC = GC_balance(seq_use)

    if not silent:
        print("Randomness Assessment - Maximum Homopolymer Length / GC Contents")
        print(f"Total Sequence Length [nt] : {total_len_raw} | Analyzed Slice Length [nt] : {analysis_len}")
        print(f"Maximum Homopolymer Length [nt] : {HP}")
        print(f"GC Contents : {GC}")

    return HP, GC


    


# 2-Dimensional Active Particle Trajectory (2D-aPT) Model
def aPT_2D(sequence: str, analysis_len: int | None = None, w_len: int = 20, t_fit: int = 20, silent: bool = False):
    ## Workflow : DNA sequence -> 20-nt Displacement data -> MSD -> MSD fitting(V,D) 
    from scipy.optimize import curve_fit
    import numpy as np
    ### 20-nt Displacement Data Generation (window = displacement data) + MSD Generation
    _STEP = {
        'A': np.array([ 1,  0], dtype=np.int64),
        'C': np.array([ 0,  1], dtype=np.int64),
        'G': np.array([-1,  0], dtype=np.int64),
        'T': np.array([ 0, -1], dtype=np.int64),
    }

    def _msd_from_windows(seq: str, w_len: int, t_fit: int) -> np.ndarray:
        s = [ch for ch in seq.upper() if ch in _STEP]
        L = len(s)
        if L < w_len:
            return np.full(t_fit + 1, np.nan, dtype=float)

        n_windows_total = L - w_len + 1
        n_windows = n_windows_total

        T = min(t_fit, w_len)
        msd_sum = np.zeros(T + 1, dtype=np.float64)

        for m in range(n_windows):
            sub = s[m: m + w_len]
            pos = np.array([0, 0], dtype=np.int64)

            for t in range(1, T + 1):
                step = _STEP[sub[t - 1]]
                pos += step
                r2 = pos[0] * pos[0] + pos[1] * pos[1]
                msd_sum[t] += float(r2)

        msd = msd_sum / float(n_windows)
        return msd
    
    ### MSD Fit (constraints : a,b>=0) : MSD(t) = a t^2 + b t = (Vt)^2 + 4Dt
    def _fit_ab_from_msd(msd: np.ndarray, t_fit: int) -> tuple[float, float]:
        if msd.size < 2 or not np.isfinite(msd[1]).item():
            return (np.nan, np.nan)

        T = min(t_fit, msd.size - 1)
        if T < 1 or np.any(~np.isfinite(msd[:T + 1])):
            return (np.nan, np.nan)

        t = np.arange(1, T + 1, dtype=np.float64)
        y = msd[1:T + 1].astype(np.float64)

        if _HAS_SCIPY:
            def f_model(x, a, b):
                return a * x**2 + b * x
            try:
                popt, _ = curve_fit(
                    f_model, t, y,
                    bounds=([0.0, 0.0], [np.inf, np.inf]),
                    maxfev=200000
                )
                a, b = float(popt[0]), float(popt[1])
                return (a, b)
            except Exception:
                pass

        X = np.stack([t**2, t], axis=1)
        coef, *_ = np.linalg.lstsq(X, y, rcond=None)
        a, b = float(coef[0]), float(coef[1])
        if a < 0.0: a = 0.0
        if b < 0.0: b = 0.0
        return (a, b)

    total_len_raw = len(sequence)
    seq_for_analysis = sequence if (analysis_len is None) else sequence[:max(0, int(analysis_len))]
    msd = _msd_from_windows(seq_for_analysis, w_len=w_len, t_fit=t_fit)
    a, b = _fit_ab_from_msd(msd, t_fit=t_fit)

    if np.isnan(a) or np.isnan(b):
        V, D = (np.nan, np.nan)
    else:
        V = float(np.sqrt(a))
        D = float(b / 4.0)

    if not silent:
        usable = sum(ch in {'A','C','G','T','a','c','g','t'} for ch in seq_for_analysis)
        print("Randomness Assessment - 2-Dimensional Active Particle Trajectory")
        print(f"Total Sequence Length (nt): {total_len_raw} | Analyzed Sequence Length (nt) : {len(seq_for_analysis)} | Displacement Data length (nt): {w_len}")
        print(f"Velocity V [L/nt]: {V}")
        print(f"Diffusion Coefficient D [L^2/nt]: {D}")

    return V, D, msd, (a, b)





# 3-Dimensional Active Particle Trajectory (3D-aPT) Model
def aPT_3D(sequence: str, analysis_len: int | None = None, w_len: int = 20, t_fit: int = 20, silent: bool = False):
    ## Workflow : DNA sequence -> 20-nt Displacement data -> MSAD -> MSAD fitting(w,Dr) 
    from scipy.optimize import curve_fit
    import numpy as np
    ### 20-nt Displacement Data Generation (window = displacement data) + MSAD Generation
    _first_map = {'A': 1, 'C': 2, 'G': 3, 'T': 4}
    _letter_map = { 1:'A',  2:'B',  3:'C',  4:'D',
                   -1:'Z', -2:'W', -3:'X', -4:'Y'}

    def _next_signed(prev: int, base: str) -> int:
        if base == 'G':
            if   prev in ( 1,):               return -3
            elif prev in ( 3, 2, 4, -1):      return  3
            elif prev in (-3, -2, -4):        return -3
        elif base == 'T':
            if   prev in ( 2,):               return -4
            elif prev in ( 1, 3, 4, -2):      return  4
            elif prev in (-1, -3, -4):        return -4
        elif base == 'A':
            if   prev in ( 3,):               return -1
            elif prev in ( 1, 2, 4, -3):      return  1
            elif prev in (-1, -2, -4):        return -1
        elif base == 'C':
            if   prev in ( 4,):               return -2
            elif prev in ( 1, 2, 3, -4):      return  2
            elif prev in (-1, -2, -3):        return -2
        raise ValueError(f"Invalid prev/base: {prev}, {base}")

    def dna_to_signed_letters(seq: str) -> list[str]:
        s = [ch for ch in seq.upper() if ch in "ACGT"]
        if not s:
            return []
        prev = _first_map[s[0]]
        out = [_letter_map[prev]]
        for k in range(1, len(s)):
            cur = _next_signed(prev, s[k])
            out.append(_letter_map[cur])
            prev = cur
        return out

    P2 = np.pi / 2.0
    ZERO = np.array([0.0, 0.0, 0.0], dtype=float)

    _INC = {
        # A row
        ('A','A'): ZERO,
        ('A','B'): np.array([ 0.0, -P2,  P2]),
        ('A','D'): np.array([ P2,  0.0, -P2]),
        ('A','X'): np.array([-P2,  P2,  0.0]),
        # B row
        ('B','A'): np.array([ 0.0,  P2, -P2]),
        ('B','B'): ZERO,
        ('B','C'): np.array([ P2,  0.0,  P2]),
        ('B','Y'): np.array([-P2, -P2,  0.0]),
        # C row
        ('C','B'): np.array([-P2,  0.0, -P2]),
        ('C','C'): ZERO,
        ('C','D'): np.array([ 0.0,  P2,  P2]),
        ('C','Z'): np.array([ P2, -P2,  0.0]),
        # D row
        ('D','A'): np.array([-P2,  0.0,  P2]),
        ('D','C'): np.array([ 0.0, -P2, -P2]),
        ('D','D'): ZERO,
        ('D','W'): np.array([ P2,  P2,  0.0]),
        # W row
        ('W','D'): np.array([-P2,  P2,  0.0]),
        ('W','W'): ZERO,
        ('W','X'): np.array([ 0.0, -P2,  P2]),
        ('W','Z'): np.array([ P2,  0.0, -P2]),
        # X row
        ('X','A'): np.array([-P2, -P2,  0.0]),
        ('X','W'): np.array([ 0.0,  P2, -P2]),
        ('X','X'): ZERO,
        ('X','Y'): np.array([ P2,  0.0,  P2]),
        # Y row
        ('Y','B'): np.array([ P2, -P2,  0.0]),
        ('Y','X'): np.array([-P2,  0.0, -P2]),
        ('Y','Y'): ZERO,
        ('Y','Z'): np.array([ 0.0,  P2,  P2]),
        # Z row
        ('Z','C'): np.array([ P2,  P2,  0.0]),
        ('Z','W'): np.array([-P2,  0.0,  P2]),
        ('Z','Y'): np.array([ 0.0, -P2, -P2]),
        ('Z','Z'): ZERO,
    }

    def _msad_from_windows(sym: list[str], w_len: int, t_fit: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        L = len(sym)
        if L < w_len + 1:  
            nan = np.full(t_fit + 1, np.nan, dtype=float)
            return nan, nan, nan

        nwin = L - w_len 
        T = min(t_fit, w_len)
        mx = np.zeros(T + 1, dtype=float)
        my = np.zeros(T + 1, dtype=float)
        mz = np.zeros(T + 1, dtype=float)

        for m in range(nwin):
            ang = np.zeros(3, dtype=float) 
            for t in range(1, T + 1):
                p = sym[m + t - 1]
                q = sym[m + t]
                ang += _INC.get((p, q), ZERO)
                mx[t] += ang[0] ** 2
                my[t] += ang[1] ** 2
                mz[t] += ang[2] ** 2

        mx /= float(nwin)
        my /= float(nwin)
        mz /= float(nwin)
        return mx, my, mz  

    ### MSAD Fit (constraints : a,b>=0) : MSAD(t) = a t^2 + b t = (wt)^2 + 2Drt (for each axis)
    def _fit_ab(msd: np.ndarray, t_fit: int) -> tuple[float, float]:
        T = min(t_fit, msd.size - 1)
        if T < 1 or np.any(~np.isfinite(msd[:T + 1])):
            return (np.nan, np.nan)
        t = np.arange(1, T + 1, dtype=float)
        y = msd[1:T + 1].astype(float)

        def f_model(x, a, b):
            return a * x**2 + b * x

        try:
            popt, _ = curve_fit(
                f_model, t, y,
                bounds=([0.0, 0.0], [np.inf, np.inf]),
                maxfev=200000
            )
            a, b = float(popt[0]), float(popt[1])
            return (a, b)
        except Exception:
            X = np.stack([t**2, t], axis=1)
            coef, *_ = np.linalg.lstsq(X, y, rcond=None)
            a, b = float(coef[0]), float(coef[1])
            return (max(a, 0.0), max(b, 0.0))

    raw_len = len(sequence)
    seq_use = sequence if (analysis_len is None) else sequence[:max(0, int(analysis_len))]
    sym = dna_to_signed_letters(seq_use)

    mx, my, mz = _msad_from_windows(sym, w_len=w_len, t_fit=t_fit)

    ax_a, ax_b = _fit_ab(mx, t_fit=t_fit)
    ay_a, ay_b = _fit_ab(my, t_fit=t_fit)
    az_a, az_b = _fit_ab(mz, t_fit=t_fit)

    wx, wy, wz = float(np.sqrt(ax_a)), float(np.sqrt(ay_a)), float(np.sqrt(az_a))
    Dx, Dy, Dz = float(ax_b / 2.0), float(ay_b / 2.0), float(az_b / 2.0)

    ### w = sqrt(wx^2 + wy^2 + wz) / Dr = sqrt(Dx^2 + Dy^2 + Dz)
    w = float(np.sqrt(wx * wx + wy * wy + wz * wz))
    DR = float(np.sqrt(Dx * Dx + Dy * Dy + Dz * Dz))

    if not silent:
        usable = sum(ch in {'A','C','G','T','a','c','g','t'} for ch in seq_use)
        print("Randomness Assessment - 3D Active Particle Trajectory")
        print(f"Total Sequence Length (nt): {raw_len} | Analyzed Sequence Length (nt): {len(seq_use)} | Displacement Data length (nt): {w_len}")
        print(f"Angular Velocity w [rad/nt]: {w}")
        print(f"Rotational Diffusion DR [rad^2/nt]: {DR}")

    return w, DR, (wx, wy, wz), (Dx, Dy, Dz)





# Binary Matrix Formation for iIsing / 31LA
def Binary_Matrix(sequence):

    import numpy as np

    dic = {'A': '00', 'C': '01', 'G': '10', 'T': '11'}
    base_to_bin = ''.join(dic[b] for b in sequence)

    bin_len = len(base_to_bin)

    mat_size = int(bin_len ** 0.5)
    analy_bin = base_to_bin[: mat_size * mat_size]

    bin_mat = np.fromiter((c == '1' for c in analy_bin), dtype=np.uint8, count=mat_size * mat_size)
    bin_mat = bin_mat.reshape(mat_size, mat_size)

    return bin_mat





# Inverse Ising (iIsing) Model
def iIsing(sequence: str, analysis_len: int | None = None, silent: bool = False):

    import numpy as np

    def calculate_ising_parameters(binary_matrix: np.ndarray, eps=1e-12):

        spin_matrix = np.where(binary_matrix == 0, -1.0, 1.0) # Convert 0 to -1 for spin |up> and |down>

        rows, cols = spin_matrix.shape
        N  = rows * cols                                      
        Nn = (rows - 1) * cols + (cols - 1) * rows              

        m_exp = np.sum(spin_matrix) / N
        m_exp = float(np.clip(m_exp, -1 + eps, 1 - eps))      

        energy_sum  = np.sum(spin_matrix[:-1, :] * spin_matrix[1:, :])  
        energy_sum += np.sum(spin_matrix[:, :-1] * spin_matrix[:, 1:])  
        e_exp = energy_sum / Nn

        # Polarization Factor γ
        gamma = m_exp

        Nt = 12 * (rows - 1) * (cols - 1) - 4
        D = ( (Nt / Nn + 1.0) * gamma**4
            + ( (4.0 * Nn) / N * (1.0 - gamma**2) - Nt / Nn ) * gamma**2
            - 1.0 )

        # Interaction Factor |λ|
        lambda_raw = (e_exp + gamma**2) / D
        lambda_abs = abs(lambda_raw) 

        # Bias Factor h 
        h_factor = (
            0.5 * np.log((1.0 + gamma) / (1.0 - gamma))
            - (2.0 * Nn * gamma * (e_exp + gamma**2)) / (N * D)
        )

        return gamma, lambda_abs, h_factor

    total_len = len(sequence)
    if analysis_len is None:
        analysis_len = total_len
    seq_slice = sequence[:analysis_len]
    acgt = {'A','C','G','T','a','c','g','t'}
    seq_use = ''.join(ch.upper() for ch in seq_slice if ch in acgt)
    bin_mat = Binary_Matrix(seq_use)
    Gamma, Lambda_abs, h = calculate_ising_parameters(bin_mat)

    if not silent:
        print("Randomness Assessment - inverse Ising")
        print(f"Total Sequence Length : {total_len} | Analyzed Sequence Length : {analysis_len} | Binary matrix shape   :, {bin_mat.shape}")
        print("Polarization Factor γ :", Gamma)
        print("Interaction Factor |λ| :", Lambda_abs)
        print("Bias Factor h         :", h)

    return Gamma, Lambda_abs, h





# 3-input 1-output Logic Algorithm (31LA) Model
def LA_31(sequence: str, analysis_len: int | None = None, silent: bool = False):

    import numpy as np

    def count_alpha_beta(array):
        dic = {'000': {'total': 0, 'count_1': 0, 'count_0': 0},
            '001': {'total': 0, 'count_1': 0, 'count_0': 0},
            '010': {'total': 0, 'count_1': 0, 'count_0': 0},
            '011': {'total': 0, 'count_1': 0, 'count_0': 0},
            '100': {'total': 0, 'count_1': 0, 'count_0': 0},
            '101': {'total': 0, 'count_1': 0, 'count_0': 0},
            '110': {'total': 0, 'count_1': 0, 'count_0': 0},
            '111': {'total': 0, 'count_1': 0, 'count_0': 0}}

        for i in range(len(array) - 1):
            for j in range(1, len(array[0]) - 2):
                three_input = str(array[i][j]) + str(array[i][j+1]) + str(array[i][j+2])
                one_output = array[i+1][j+1]

                if three_input in dic:
                    dic[three_input]['total'] += 1
                    if one_output == 1:
                        dic[three_input]['count_1'] += 1
                    else:
                        dic[three_input]['count_0'] += 1

        total_all = sum(value['total'] for value in dic.values())

        result = {}
        for three_input, value in dic.items():
            total = value['total']
            count_1 = value['count_1']
            count_0 = value['count_0']
            
            ratio_alpha = count_1 / total if total > 0 else np.nan
            ratio_beta = total / total_all if total_all > 0 else np.nan

            result[three_input] = {
                'alpha': ratio_alpha,
                'beta': ratio_beta,
                'count_0': count_0,
                'count_1': count_1}

            result[three_input] = (ratio_alpha, ratio_beta)

        return result

    
    def rms(values, mean):
        v = np.asarray(values, dtype=float)
        return float(np.sqrt(np.nanmean((v - mean) ** 2)))
    
    total_len = len(sequence)
    if analysis_len is None:
        analysis_len = total_len
    seq_slice = sequence[:analysis_len]
    acgt = {'A','C','G','T','a','c','g','t'}
    seq_use = ''.join(ch.upper() for ch in seq_slice if ch in acgt)
    bin_mat = Binary_Matrix(seq_use)
    d = count_alpha_beta(bin_mat)

    keys = [f"{i:03b}" for i in range(8)]
    alpha_vals = [d[k][0] for k in keys]
    beta_vals  = [d[k][1] for k in keys]

    alpha_mean = 0.5   # Expectation value of alpha
    beta_mean  = 0.125 # Expectation value of beta
    alpha_rms  = rms(alpha_vals, alpha_mean)
    beta_rms   = rms(beta_vals,  beta_mean)

    if not silent:
        print("Randomness Assessment - 3-input 1-output Logic Algorithm")
        print(f"Total Sequence Length : {total_len} | Analyzed Sequence Length : {analysis_len} | Binary matrix shape : {bin_mat.shape}")
        print("Root Mean Square of Alpha (output bias):", alpha_rms)
        print("Root Mean Square of Beta (input bias) :", beta_rms)

    return alpha_vals, beta_vals, alpha_rms, beta_rms