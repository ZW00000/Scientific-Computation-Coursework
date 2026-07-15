### Import modules ###
import numpy as np
import matplotlib.pyplot as plt
### No further imports should be required ###



### Functions provided for the coursework ###

def centred_difference(x,h,f):
    """
    Approximate the second derivative of a function f at a point x using
    the standard centred three-point finite difference approximation.

    Inputs:
    ----------
    x (float) : the value at which to approximate the derivative
    h (float) : the displacement to use in the derivative approximation
    f (function) : the function to be differentiated

    Outputs:
    ----------
    derivative_approximation (float) : the approximation to the derivative
    """

    # Construct the standard centred difference approximation of the
    # second derivative.
    derivative_approximation = (f(x+h)-2*f(x)+f(x-h))/(h*h)

    return derivative_approximation


def trapezoidal_integration(a,b,f):
    """
    Approximate the definite integral of a function f over an interval
    [a,b] using the trapezoidal rule.

    Inputs:
    ----------
    a (float) : the lower limit of integration
    b (float) : the upper limit of integration
    f (function) : the function to be integrated

    Outputs:
    ----------
    integral (float) : the approximation to the integral
    """

    # Compute the trapezoidal rule approximation
    integral = 0.5*(b-a)*(f(a)+f(b))

    return integral

### End of provided functions



### Functions to be edited for the coursework ###

### QUESTION 1 - derivative approximation
def approximate_derivative(x,h,nvalues,f,d2fdx2,produce_fig):
    """
    Approximate the second derivative of a function f using centred
      difference method with different step size h and compute the truncation
      error with respect to the different size of h.

      Inputs:
      ----------
      x : float
        The exact point to approximate
      h : numpy.ndarray
        The step size of the approximation
      nvalues : integer
        The number of elements in h
      f : function
        The function to be differentiated
      d2fdx2 : function
        The exact second derivative of f
      produce_fig : bool
        The Boolean input indicating whether to generate the plot or not

      Outputs:
      ----------
      approx_values : numpy.ndarray
        A numpy.ndarray with shape (nvalues,) containing
        the approximated second derivative values corresponding to each step size in h.
      error_values : numpy.ndarray
        A numpy.ndarray with shape (nvalues,) containing
        the absolute errors of the approximations.
      fig : matplotlib.figure
        The generated matplotlib figure object if produce_fig
        is True; returns None otherwise.
    """

    # Remove the following two lines when you have completed the code
    
    # Initialize the approx_values and the exact value
    approx_values = np.zeros(nvalues)
    exact_value = d2fdx2(x)

    # For loop to compute the approx value and absolute error
    for i in range (0,nvalues):
        approx_values[i] = centred_difference(x, h[i], f)
    # Compute the absolute error
    error_values = np.abs(exact_value - approx_values)

    # Decide whether to plot the graph or not
    if produce_fig:
        # Initialize the plot
        fig = plt.figure()
        # Plot the absolute error
        plt.loglog(h, error_values, marker='o', linestyle='-')
        plt.title("Truncation error vs step size h")
        plt.xlabel("Step size h")
        plt.ylabel("Absolute error")
    else:
        fig = None # Ensure the return value is non-empty

    return approx_values, error_values, fig


### QUESTION 2 - extrapolation
def extrapolate_derivative(x,h,nvalues,nlevels,r,f,d2fdx2):
    """
    f1: It is a smooth function, and its central difference expansion
    has an error expansion of even power terms. As a result the richardson
    extrapolation is effective. From the plot that the function returned
    it can be observed that for the same step size, the error decreases as the
    extrapolation level increases. Moreover, the slope get steeper as the level
    increases, which also agrees with the effectiveness of the method.

    f2: The 3rd derivative of the function is not continuous (0 on the left side
    of 1 and 6 on the right side of 1), which means that the richardson method will
    fail to eliminate the 3rd derivative term because the algorithm is based on the
    assumption that the error terms have even powers. From the plot it can be observed
    that the error lines of all levels are parallel and approximately equal to 1 which
    indicating that the order of convergence does not improved as the level get higher.

    Modification: As the order of convergence of f2 is O(h), we can change the denominator
    factor from r**(2*i) to r**(i) and this will eliminate the h term. Alternatively
    we can apply forward difference method instead to avoid the discontinuity.
    """
    # Remove the following two lines when you have completed the code
    error_values = np.zeros((nvalues, nlevels + 1))
    approx_matrix = np.zeros((nvalues, nlevels + 1))
    initial_approx,initial_errors,_ = approximate_derivative(x,h, nvalues, f, d2fdx2, produce_fig=False)

    # Compute the exact value
    exact_value = d2fdx2(x)
    # Initialize the approxi_matrix and error_values matrix
    approx_matrix[:, 0] = initial_approx
    error_values[:, 0] = initial_errors

    # Nested for loop to proceed Richardson Extrapolation and compute the error
    for i in range (1, nlevels + 1):
        factor = r ** (2 * i)
        for j in range (nvalues - i):
            approx_matrix[j, i] = (factor * approx_matrix[j + 1, i - 1] - approx_matrix[j, i - 1]) / (factor - 1)
            error_values[j, i] = np.abs(exact_value - approx_matrix[j, i])

    # Initialize the plot
    fig = plt.figure()
    
    # Plot the error lines of all the extrapolation levels
    for k in range (nlevels + 1):
        h_valid = h[: nvalues - k]
        error_valid = error_values[: nvalues - k, k]
        plt.loglog(h_valid, error_valid, label=f'level {k}, $N_{k}$')
    
    # Set the plot
    plt.title('Extrapolation Errors vs Step Size')
    plt.xlabel('Step Size ($h_k$)')
    plt.ylabel('Absolute Error')
    plt.legend()
    plt.grid(True, which="both", ls="--")

    return error_values, fig


# QUESTION 3 - Gauss integration rule
def gauss_integration(a,b,f):
    """
    Function to approximate the function f on interval [a, b] using
    gauss integration method.
    
     Inputs:
     ----------
     a : float
         The left end point of the interval
     b : float
         The right end point of the interval
     f : function
         The function to be evaluated

     Outputs:
     ----------
     integral : float
        The approximated integral of f on the interval [a, b]
    """

    # Remove the following line when you have completed the code
    
    # Compute the initial weight
    w_1 = (b - a) / 2
    w_2 = (b - a) / 2
    # Compute the initial points
    x_1 = (b - a) * (-1 / np.sqrt(3)) / 2 + (b + a) / 2
    x_2 = (b - a) * (1 / np.sqrt(3)) / 2 + (b + a) / 2

    # Compute the approximated integral
    integral = w_1 * f(x_1) + w_2 * f(x_2)

    return integral


# QUESTION 4 - composite numerical integration
def composite_integration(a,b,npanels,f,f_int,integration_rule):
    """
    Function to approximate the integral by applying
    composite numerical integrations rules

     Inputs:
     ----------
     a : float
         The left end point of the interval
     b : float
         The right end point  of the interval
     npanels : integer
         Number of panels to subdivide the interval into
     f : function
         The function to be evaluated
     f_int : function
         The indefinite integral of the function f
     integration_rule : function
         Contain the function which implements an integration rule that
         will be applied to evaluate the integral

     Outputs:
     ----------
     integral : float
          The value of the approximation
     error_value : float
         The absolute value of the error
    """

    # Remove the following two lines when you have completed the code
    
    # Compute the sub-interval length
    l = (b - a) / npanels
    integral = 0
    # For loop to compute the integral
    for i in range (npanels):
        # Compute the endpoints of the sub-interval
        x_1 = a + i * l
        x_2 = a + (i + 1) * l
        integral += integration_rule(x_1, x_2, f)

    # Compute the error
    error_value = np.abs(f_int(b) - f_int(a) - integral)

    return integral, error_value


# QUESTION 5 - errors in composite numerical integration
def composite_errors(a,b,npanels,f,d2fdx2,d4fdx4,f_int):
    """
    f1: The function is smooth and the high order derivatives also exist.
    From the plot, it can be observed that the error is strictly below the error
    bound for each of the methods, and the slope of error bound line of Gaussian
    method is steeper than the trapezoidal method, which indicates a higher order
    of convergence. Notably, as the npanels get larger, the actual error of
    Gaussian method reach the limit of the machine precision, and beyond its theoretical
    error bound.

    f2: The function has singularity at 0, as a result, the higher order derivative of
    this function will tend to infinity. Therefore, the method fails to estimate the
    error bound, since the function is not sufficiently smooth. From the plot, it can
    be observed that the computed error bounds are much  higher than the actual error，
    since the computed error bounds depend on the closest midpoint of the interval. Additionally,
    the error line of the Gaussian method is almost parallel to the error line
    of Trapezoidal method, indicating that Gauss method loses its higher-order convergence advantage.
    Notably, the Gaussian theoretical error bound drops below the actual error computed
    indicating the failure of the theoretical bound formula.
    """

    # Remove the following three lines when you have completed the code
    
    # Initialize the error_values and error_bounds
    error_values = np.zeros((2, npanels.size))
    error_bounds = np.zeros((2, npanels.size))
    
    # Calculate the length of the sub-interval
    l = (b - a)/ 1000
    # Generate the mid-points
    x_mid = np.linspace(a + l / 2, b - l / 2, 1000)
    # Compute the maximum of 2nd and 4th derivative
    max_d2 = np.max(np.abs(d2fdx2(x_mid)))
    max_d4 = np.max(np.abs(d4fdx4(x_mid)))
    
    # For loop to evaluate the error and error bound with respect to different npanels size
    for k in range (npanels.size):
        n = npanels[k]
        _,error_values[0, k] = composite_integration(a, b, npanels[k], f, f_int, trapezoidal_integration)
        _,error_values[1, k] =  composite_integration(a, b, npanels[k], f, f_int, gauss_integration)

        error_bounds[0, k] = (max_d2 * (b - a)**3) / (12 * float(n)**2)
        error_bounds[1, k] = (max_d4 * (b - a)**5) / (4320 * float(n)**4)
        
    # Initialize the plot
    fig, ax = plt.subplots(figsize=(10, 6))
    # Plot the error value and bound for trapezoidal method
    ax.loglog(npanels, error_values[0], 'o-', label='Trapezoidal Error')
    ax.loglog(npanels, error_bounds[0], '--', label='Trapezoidal Error Bound')
    # Plot the error value and bound for gaussian method
    ax.loglog(npanels, error_values[1], '*-', label='Gauss 2-point Error')
    ax.loglog(npanels, error_bounds[1], '--', label='Gauss 2-point Error Bound')
    
    # Set the axis
    ax.set_xlabel('Number of Panels (N)')
    ax.set_ylabel('Absolute Error / Bound')
    ax.set_title('Integration Error and Bounds vs Number of Panels')
    ax.legend()
    ax.grid(True, which="both", ls="--", alpha=0.5)

    return error_values, error_bounds, fig


# QUESTION 6 - landing time computation
def compute_time(a,b,Nmax,TOL,hinitial,vterm):
    """
    Newton's method is selected as the non-linear solver. As we have to find
    the root of the function F defined as F(t) = Hinitial - integral_0^T v(t) dt and the
    derivative of F is exactly -v(t). Therefore, there is no need to evaluate the
    derivative of the F separately when applying the Newton's method. Moreover, the convergence
    rate of the Newton's method is fast.

    Gaussian method is selected as the integration rule. The accuracy of the method is higher
    trapezoidal rule. This ensures the approximation with less npanels and evaluations
    of v(t) as a result.

    Additional parameters:

    initial landing_time = hinitial / vterm
    This setting of initial landing time assumes that the time for the object to 
    reach the vterm is close to zero, it will also be very close to the root, 
    strictly minimizing the number of iterations needed to converge.

    npanels = 434  
    By refining the grid, the result root stabilized at 200.353 (this is accurate to 3
    decimal places). And the miniumum npanels to achieve this accuracy is npanels = 434.

    Evaluation times of v(t): 2607
    The evaluation of v the code has carried out can be calculated by：
    times = niters * (npanels * 2 + 1) as for each iteration the gaussian
    method will evaluate the v for nappnels * 2 times and the Newton's method
    will evaluate the v for 1 time.
    Therefore, the times that v has been evaluated = 3 * (434 * 2 + 1) = 2607
    """

     # Initialize the settings
    g = 9.81
    v = lambda t: vterm * np.tanh((g * t) / vterm)
    f_int = lambda x: 0
    niters = 0
    landing_time = hinitial / vterm
    npanels = 434

    # Remove the following two lines when you have completed the code
    # While loop to compute the value
    while niters <= Nmax:
        u, _ = composite_integration(0, landing_time, npanels, v, f_int, gauss_integration)
        landing_initial = landing_time

        # Newton's method to solve approximate the root
        landing_time = landing_time + (hinitial - u) / v(landing_time)
        # Compute the absolute difference between steps
        error = np.abs(landing_time - landing_initial)
        niters = niters + 1

        if error < TOL:
            break

    return landing_time, niters

#### Your submission should have no code after this point ####
