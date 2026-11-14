% Regenerate the 'Bootstrap' sheet of Fig. 2f (Source Data) of Luo et al., Nature Ecology &
% Evolution 9, 1414-1425 (2025), doi 10.1038/s41559-025-02753-0.
%
% Recipe:  rng(0);  z = randn(1000,1);  column = a + b*z     (the same z for all five columns)
%
% In MATLAB this is exactly the recipe above. GNU Octave's randn is a different algorithm, so in
% Octave the script loads the same Mersenne Twister state (mt19937_seed5489_state.txt: MATLAB's
% rng(0)) and ports MATLAB's ziggurat from the uniform doubles `rand` returns. That port differs
% from MATLAB's randn by up to ~6e-8, far below the 4-decimal precision of the published cells.

names = {'stand age', 'MAT', 'PAR', 'MAP', 'PFTs'};
a = [1.6489388605, 2.9531430086, 2.5040426765, 2.2981642349, 2.6527140734];
b = [0.3539373311, 0.615790999, 0.3881273422, 0.3084121738, 0.6203746503];
n = 1000;

if ~exist('OCTAVE_VERSION', 'builtin')
  rng(0);                                  % MATLAB default Mersenne Twister
  z = randn(n, 1);
else
  rand('state', load('mt19937_seed5489_state.txt'));
  N = 256; R = 3.6541528853610088; V = 0.00492867323399;
  f = @(x) exp(-0.5*x.^2);
  X = zeros(1, N+1);                       % X(k+1) is layer k of the ziggurat
  X(N+1) = V/f(R);  X(N) = R;
  for i = N-2:-1:1
    X(i+1) = sqrt(-2*log(V/X(i+2) + f(X(i+2))));
  end
  z = zeros(n, 1); k = 0;
  while k < n
    U = rand();                            % two 32-bit words: (A*2^26 + B)/2^53
    A = floor(U*2^27); B = round((U*2^27 - A)*2^26);
    u = 2*U - 1;
    j = floor(B/2^18) + 1;                 % layer index (top byte of the second word) + 1
    x = u*X(j+1);
    if abs(x) < X(j)
      k++; z(k) = x;
    elseif j == N
      while true
        e1 = -log(rand())/R; e2 = -log(rand());
        if e2 + e2 >= e1*e1, break; end
      end
      k++; if u > 0, z(k) = R + e1; else, z(k) = -(R + e1); end
    else
      y = f(X(j+1)) + rand()*(f(X(j)) - f(X(j+1)));
      if y < f(x), k++; z(k) = x; end
    end
  end
end

P = dlmread('Fig2f_bootstrap_variable_importance.csv', ',', 1, 1);   % 1000 x 5
n_ok = 0;
for c = 1:5
  g = a(c) + b(c)*z;
  ok = abs(P(:, c) - g) <= 0.00005;
  n_ok = n_ok + sum(ok);
  printf('%s: %d of %d cells reproduced at 4 decimals (largest |published - generated| = %.6f)\n', ...
         names{c}, sum(ok), n, max(abs(P(:, c) - g)));
end
printf('\n%d of %d published cells (Fig.2f, five columns, 1,000 rows) reproduced at 4 decimals.\n', n_ok, 5*n);
if n_ok < 5*n, exit(1); end
