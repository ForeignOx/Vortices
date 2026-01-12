% Parameters
m=1;
lambda = 2;
winding = 2;

% Number of gridpoints and domain size
N = 500; L = 10;

% Spatial grid and grid spacing
r = linspace(0,L,N);
dr = r(2)-r(1);

% Initial condition
p0 = m*tanh(r) ;
p1 = m*tanh(r);

% Initialize the spatial parameters for simulation
T = 30; dt = 0.001; time = 0:dt:T;

% Preallocate the solution array
phi = zeros(N, length(time));
phi(:, 1) = p0;
phi(:, 2) = p1; % Set initial condition


function Lap = radial_laplacian(vec, r, dr,N)
    Nloc = numel(r);
    Lap = zeros(Nloc,1);
    Lap(1) = 2*(N+1)*vec(2) / dr^2;
    % interior points
    for i = 2:(Nloc-1)
        phi_rr = (vec(i+1) - 2*vec(i) + vec(i-1)) / dr^2;
        phi_r  = (vec(i+1) - vec(i-1)) / (2*dr);
        Lap(i) = phi_rr + (1 / r(i)) * phi_r-(N/r(i))^2*vec(i);
    end
    Lap(end) = 0;
end



% Time-stepping loop for the simulation
for n = 2:length(time)-1
   phi(:,n+1) = 2*phi(:,n) - phi(:,n-1) + (dt^2)*(radial_laplacian(phi(:,n),r,dr,winding)+lambda/2*(m^2-phi(:,n).^2).*phi(:,n));
end

close all;


% saveToGif(r,phi,"animated.gif",[0,L,-2,2],100)
animateVortex(L,r,phi,'hi.gif',200,winding)


function animateVortex(L,r,phi,name,frames,N)
    Nx = 400;
    Ny = 400;
    x = linspace(-L, L, Nx);
    y = linspace(-L, L, Ny);
  
    [X,Y] = meshgrid(x,y);
    R = sqrt(X.^2 + Y.^2);
    Theta = atan2(Y,X);

    phi_on_grid = interp1(r, phi(:,1), R, 'linear', 'extrap');
    Phi_xy = phi_on_grid .* exp(1i * Theta);
    plt = surf(X, Y, abs(Phi_xy), 'EdgeColor', 'none');
    axis([-10,10,-10,10,0,2])
    for i = 1:frames
        axis([-10,10,-10,10,0,1.5])
        %exportgraphics(gcf,name,'Append',true);
        phi_on_grid = interp1(r, phi(:,round(i*end/frames)), R, 'linear', 'extrap');
        Phi_xy = phi_on_grid .* exp(N*1i * Theta);
        plt.ZData = abs(Phi_xy);
        drawnow;
    end
end

