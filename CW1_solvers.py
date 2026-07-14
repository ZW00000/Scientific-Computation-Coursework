"""
Main Python script for submission
Implements the required functions for CW1.
"""
import numpy as np
import matplotlib.pyplot as plt

def show_answer(func, word_limit=40):
    """
    Do not remove or modify this function
    """
    
    text = func.__doc__ or ""
    words = text.split()

    limited = words[:word_limit]
    truncated = len(words) > word_limit

    result = " ".join(limited)
    if truncated:
        result += " ...[truncated]"

    return result


def fixedpoint_with_stopping(g, p0, Nmax, TOL, p=None, C=None, k=None):
    """
    Fixed-point iteration Method with stopping criterion: Returns an array 
    which stores approximation after each iteration until the Nmax steps or the 
    tolerance is satisfied. Optionally returns the plot showing the behavior of 
    the convergence if the exact solution is given.
    
    Inputs:
    ----------
    g : function
        Input function for which the fixed point is to be found.
    p0 : floating point
        Initial approximation
    Nmax : integer
        Number of interations to be performed.
    TOL : float
        The tolerance for the stopping criterion.
    p : float, optional
        The exact root if given. Default is None.
    C : float, optional
        A positive constant for the error bound |p - p_n| <= C * k^n. 
        Default is None.
    k : float, optional
        A positive constant for the error bound |p - p_n| <= C * k^n. 
        Default is None.
        
    Returns
    -------
    p_array : numpy.ndarray
        A 1D array with shape (m, ). Containing the approximations after each 
        iteration until Nmaxth iteration.  
    fig : matplotlib.figure Figure, optional.
        The matplotlib figure containing the absolute error between p_n and p.
        Logarithmic scale is applied on the y_axis.(This will be returned if p is not None)
    ax : matplotlib.axes Axes, optional.
        The matpolotlib axes corresponding to the generated plot.
        (This will be returned if p is not None.) 
          
    """
    # Initialize the array with zeros
    p_array = np.zeros(Nmax)
    
    # Write your code for fixed point iteration according to the instructions:
        
    # Initialize the starting point of the iteration
    p_previous = p0
    # Handle the situation which can not satisfy the tolerance within Nmax iterations
    m = Nmax
    
    # For loop to perform the iteration
    for i in range(1, Nmax + 1):
        p_current = g(p_previous) # Update
        p_array[i - 1] = p_current # Save update to array
        # Check stopping criterion
        if abs(p_current - p_previous) <= TOL:
            m = i
            break
        p_previous = p_current 
    # Reshape p_array to size (m, )    
    p_array = p_array[:m]


    fig = ax = None

    # Write your code to generate plots according to the instructions:
    # Check whether p is None or not, the error plot will be generated if p is not None
    if p is not None:

        m_iterate = np.arange(1, len(p_array) + 1)
        # Compute the error
        abs_error = np.abs(p - p_array)
        
        # Set the plot
        fig, ax = plt.subplots()
        ax.set_yscale("log")
        ax.set_xlabel("$m$")
        ax.set_ylabel("$|p-p_m|$")
        ax.set_title("Convergence behaviour")
        ax.grid(True)
        ax.plot(m_iterate, abs_error, "d", label="Error fixed point", linestyle="-")

        # Add legend
        ax.legend(fontsize=16, loc = 'best')
        
        # Check whether C, k is None or not, the error bound will be ploted only if they are not None
        if C is not None and k is not None:
            ax.plot(m_iterate, C * (k ** m_iterate), "+", label="$Ck^n$", linestyle="--")
            # Add legend
            ax.legend(fontsize=16, loc='best')


    if fig is not None and ax is not None:
        return p_array, fig, ax
    else:
        return p_array

def q1B_answer():
    """
    Answer to Question 1b(i): Linear.
    
    Answer to Question 1b(ii): Since the derivative of g at p is not zero, the 
    fix-point iteration can only converge linearly, for super linearly 
    convergence the derivative must be zero.
        
        
    """
    pass

def q1C_answer():
    """
    Answer to Question 1c(i): No.
    
    Answer to Question 1c(ii): Theorem 1.6 states a sufficient condition for 
    linear convergence. Since the derivative at fixed point p = 0 is zero, which 
    indicates that the linear term vanishes so it converges in a higher order 
    faster than linear (quadratic).

        
    """
    pass

def newton_with_stopping(f,df, p0,Nmax,TOL,p=None):
    """
    Newton's Method with stopping criterion: Returns an array 
    which stores approximation after each iteration until the Nmax steps or the 
    tolerance is satisfied. Optionally returns the plot showing the behavior of 
    the convergence if the exact solution is given.
    
    Inputs:
    ----------
    f : function
        Input function for which the zero is to be found.
    df : function
        Derivative of the input function
    p0 : float
        Initial approximation of the root to start the Newton's method.
    Nmax : integer
        Maximum number of the iterations to be performed.
    TOL : float
        The tolerance for the stopping criterion.        
    p : float, optional
        The exact root if given. Default is None.
        
    Returns
    -------
    p_array : numpy.ndarray,
        Array containing the sequence of approximations, the shape is (m, ).
    fig : matplotlib.figure Figure, optional.   
        The matplotlib figure containing the absolute error between p_n and p.
        Logarithmic scale is applied on the y_axis.(This will be returned if p is not None)
    ax : matplotlib.axes Axes, optional.
        The matpolotlib axes corresponding to the generated plot.
        (This will be returned if p is not None.)
    """
   
    # Initialize the array with zeros
    p_array=np.zeros(Nmax,)
    
    #Write your code for Newton's method according to the instructions:
    
    # Handle the situation which can not satisfy the tolerance within Nmax iterations
    m = Nmax
    
    n = 1
    while n <= Nmax:
        p0 = p0 - f(p0) / df(p0) # Update
        p_array[n - 1] = p0 # Save update to array
        
        # Check stopping criterion
        if np.abs(f(p0)) <= TOL:
            m = n
            break
        n = n + 1 # Update n after the interation
    # Reshape p_array to size (m, )
    p_array =  p_array[:m]

      
    fig = ax = None

    # Write your code to generate plot according to the instructions:
    # Check the value of p and set the plot if it is not None
    if p is not None:
        m_iterate = np.arange(1, len(p_array) + 1)
        abs_error = np.abs(p - p_array)

        fig, ax = plt.subplots()
        # Apply logarithmic scale in the y-axis
        ax.set_yscale("log")  

        # Set the plot
        ax.set_xlabel("$m$")
        ax.set_ylabel("$|p-p_m|$")
        ax.set_title("Convergence behaviour")
        ax.grid(True)
        ax.plot(m_iterate, abs_error, "o", label="Error Newton's Method", linestyle="-")
        
        # Add legend
        ax.legend(fontsize=16, loc='best')


    if fig is not None and ax is not None:
        return p_array, fig, ax
    else:
        return p_array


def q2B_answer():
    """
    Answer to Question 2b(i): Yes.

    Answer to Question 2b(ii): The derivative of f at p is zero while corollary 
    1.2 requires the derivative of f at p to be non-zero for quadratic convergence.
    """
    pass

def secant_with_stopping(f, p0, p1, Nmax, TOL):
    """
    
    Secant Method with stopping criterion: Returns an array 
    which stores approximation after each iteration until the Nmax steps or the 
    tolerance is satisfied. Optionally returns the plot showing the bahavior of 
    the convergence if the exact solution is given.
    
    Inputs:
    ----------
    f : function
        Input function for which the zero is to be found.
    p0 : float
        Initial approximation to start the Secant method.
    p1 : float
        Initial approximation to start the Secant method
    Nmax : integer
        Maximum number of the iterations to be performed.
    TOL : float
        The tolerance for the stopping criterion.        
        
    Returns
    -------
    p_array : numpy.ndarray,
        Array containing the sequence of approximations, the shape is (m, ).
    
    """
    # Initialize the p_array with zeros
    p_array=np.zeros(Nmax,)
    
    #Write your code for Secants's method according to the instructions:
    # Store the initial p1 in the p_array
    p_array[0] = p1
    # Compute the corresponding function values
    q0 = f(p0)
    q1 = f(p1)
    m = Nmax
    # Handle the situation which can not satisfy the tolerance within Nmax iterations
    n = 2
    
    while n <= Nmax:
        # Prevent division by zero
        if np.abs(q1 - q0) < 1e-15:
            p_approx = p1 - q1 * (p1 - p0) / 1e-15
            p_array[n - 1] = p_approx
        # Apply secant method
        else:
            p_approx = p1 - q1 * (p1 - p0) / (q1 - q0)
            p_array[n - 1] = p_approx
        # Check the stopping criterion
        if np.abs(p_approx - p1) <= TOL * (1 + np.abs(p_approx)):
            m = n
            break
        n = n + 1 # Update n
        
        # Update the points and function values for the next iteration 
        p0 = p1 
        p1 = p_approx
        q0 = q1
        q1 = f(p_approx)
    # Reshape p_array
    p_array = p_array[:m]    
    
    return p_array





def bisection_simple(f, a, b, Nmax):
    """
    Bisection Method: Returns a numpy array of the
    sequence of approximations obtained by the bisection method.

    Inputs:
    ----------
    f : function
        Input function for which the zero is to be found.
    a : float
        Left side of interval.
    b : float
        Right side of interval.
    Nmax : integer
        Number of iterations to be performed.

    Returns
    -------
    p_array : numpy.ndarray,
            Array containing the sequence of approximations.
            The shape is (Nmax,)
    """

    # Initialise numpy array of size Nmax
    p_array = np.zeros(Nmax, )

    # Begin bisection method:
    fa = f(a)
    for n in range(Nmax):
        p = (a + b) / 2  # midpoint
        fp = f(p)  # evaluate f at midpoint
        # define new interval
        if fp * fa > 0:
            a = p
            fa = fp
        else:
            b = p
        p_array[n] = p
    return p_array



def plot_convergence(p, f, df,  p0_newton, p0_sec, p1_sec,Nmax, TOL):
    """
    Currently this function plots the error |p-p_n| obtained via Newton's and
    Secant methods encoded in the functions above (once completed). 
    You must modify this modify this function to include bisection method 
    following the instructions. 
    
    
    Inputs:
    ----------
    p: float
        Eact root    
    f : function
        Input function for which the zero is to be found.
    df : function
        Derivative of the input function for which the zero is to be found.
    p0_newton : float
        initial approximation for Newton's method'
    p0_sec : float
        initial approximation for secant method
    p1_sec : float
        initial approximation for secant method
    Nmax : integer
        Number of iterations to be performed.
    TOL : float
        Tolerance for stopping criteria

    Output:
    -------
    fig, ax: matplotlib.pyplot objects of the figure that is produced
    

    """
    a = min(p0_sec,p1_sec)
    b = max(p0_sec,p1_sec)
    methods = ["bisection", "newton", "secant"]

    # map method name -> function that returns the iterate list/array
    runners = {
        "newton": newton_with_stopping(f, df, p0_newton, Nmax, TOL),
        "secant": secant_with_stopping(f, p0_sec, p1_sec, Nmax, TOL),
        "bisection": bisection_simple(f, a, b,Nmax)
    }
    #define plotting style
    styles = {
        "newton": dict(marker="*", linestyle="--", color="blue",  label="Newton"),
        "secant": dict(marker="o", linestyle="-",  color="black", label="Secant"),
        "bisection": dict(marker="*", linestyle="-", color="green", label="Bisection")
    }



    fig, ax = plt.subplots()
    ax.set_yscale("log")
    ax.set_xlabel("iteration ($n$)", fontsize=16)
    ax.set_ylabel(r"$|p - p_{n}|$", fontsize=16)
    ax.grid(True)
    
    #loop over methods and plot errors
    
    for m in methods:
        iters =runners[m]
        n = np.arange(1, len(iters) + 1)
        ax.plot(n, np.abs(iters - p), **styles[m])

    ax.legend(fontsize=16, loc="best")
    
    return fig, ax
    

def q4B_answer():
    """
    Answer to Question 4b(i): Yes. Since f is continuous on the interval [-2. -1], 
    and f(-2) = -2 < 0, f(-1) = 3 > 0, the bisection method is guaranteed to 
    converge under this condition.
        
    
    Answer to Question 4b(ii): No. Newton's method only converges when the p0 
    chosen is close enough to the exact root, thus converge locally. When the 
    p0 chosen is not close enough to the exact root p the method may diverge.
        
    
    Answer to Question 4b(iii): Yes, Newton's method failed. The method went 
    into infinite oscillating cycles between p0 = 0, p1 = 1, p2 = 0 ..., 
    without approaching the exact root.
    
    """
    pass


def scaled_pivoting(A, b ,m):
    """
    Returns an array representing the augmented matrix tildeA arrived at by starting
    from the augmented matrix [A b] and performing forward elimination, with scaled
    partial pivoting, until all of the entries elow the main diagonal are 0, assuming
    the matrix A is such that this can be done.
    
    Parameters
    ----------
    A : numpy.ndarray of shape (n, n)
        Array representing the square matrix A.
    b : numpy.ndarray with shape (n, 1)
        Array representing the column vector b.
    m : integer
        Prematurely stop the Gaussian elimination with scaled partial pivoting 
        algorithm as indicated above.
        
    Returns
    -------
    tildeA : numpy.ndarray of shape (n, n + 1)
        Array representing the augmented matrix tildeA.
    perm : numpy.ndarray with shape (n, )
        Array representing the permutation vector that records the row ordering
    
    """
    
    #Write your code for scaled partial pivoting according to the instructions:
        
    # Initialize the augmennted matrix
    tildeA = np.hstack((A, b)).astype(float)
    # Initialize the steps n
    n = np.shape(A)[0]
    # Initialize the permutation vector
    perm = np.arange(n)
    # Find the maximum of each row and use s to contain them
    s = np.max(np.abs(A), axis=1).astype(float)
    
    # For loop to check the zero rows
    for i in range(n):
        if s[i] == 0:
            raise ValueError("The matrix has zero rows, which is singular.")
            
    # For loop to apply m steps of iterations
    for k in range(m):
        
        # Compute scaled factors
        ratio = np.abs(tildeA[k:, k]) / s[k:]
        r = np.argmax(ratio) + k
        
        # Check whether the scaled factors in kth row is the maximum
        if r != k:
            # Swap the rows
            tildeA[[k, r]] = tildeA[[r, k]]
            perm[[k, r]] = perm[[r, k]]
            # Swap the scaling factors
            s[[k, r]] = s[[r, k]]

        for j in range(k + 1, n):
            multi = tildeA[j, k] / tildeA[k, k]
            # Set tildeA_ij = 0
            tildeA[j, k] = 0
            # Compute m_ij = a_ji / a_ii
            tildeA[j, k+1:] -= multi * tildeA[k, k + 1:]

    return tildeA, perm



def backward_substitution(tildeA):
    """
    Returns an array representing the solution x of Ax=b computed using
    backward substitution after the augmented matrix tildeA has been sucesfully computed
    via Gaussian elimination.

    Parameters
    ----------
    tildeA : numpy.ndarray of shape (n,n+1)
        Array representing the augmented matrix [U v].
    n : int
        Integer that is at least 2.

    Returns
    -------
    x : numpy.ndarray of shape (n,1)
        Array representing the solution x.
    """
    n = np.shape(tildeA)[0]
    x = np.zeros([n, 1])

    # check for a_{n,n} =0
    if tildeA[n - 1, n - 1] == 0:
        raise ValueError("The system does not have unique solution.")

        # start back substitution
    x[n - 1] = tildeA[n - 1, n] / tildeA[n - 1, n - 1]

    for i in np.arange(n - 1, 0, -1):
        # Computing the sum
        s = 0
        for j in np.arange(i + 1, n + 1):
            s = s + tildeA[i - 1, j - 1] * x[j - 1]
        x[i - 1] = (tildeA[i - 1, n] - s) / tildeA[i - 1, i - 1]

    return x



def sp_solve(A,b):
    """
    Returns an array representing the solution x of Ax = b computed using backward
    substitution after the augmented matrix tildeA has been successfully computed
    via previous elimination function
    
    Parameters
    ----------
    A : numpy.ndarray of shape (n , n)
      Array representing the squared matrix A.
    b : numpy.ndarray with shape (n, 1)
      Array representing the column vector b. 
    Returns
    -------
    x : numpy.ndarray of shape (n, 1)
        Array representing the solution x.
    """
    
    #Write your code to solve the system according to the instructions:
        
    # Initialize the variables
    n = np.shape(A)[0]
    
    # Call scaled _pivoting function to obtain tildeA
    tildeA, _ = scaled_pivoting(A, b, n - 1)
    
    # Call backward substitution to obtain solution x
    x = backward_substitution(tildeA)
    
    return x

            


def q5C_answer():
    """
    Answer to Question 5ci: X = [-1, 1, 1] 
    
    Answer to Question 5cii: The code breaks. As 10^(-16) is smaller than the half 
    of the machine epsilon, 1 + 10^(-16) rounds to 1 instead, which leads to the 
    singularity of the matrix. And the denominator is zero due to this, the code 
    breaks down as a result.
    
        
    """
    pass
