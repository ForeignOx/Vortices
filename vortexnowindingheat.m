% Parameters
m=1;
lambda = 2;

% Number of gridpoints and domain size
N = 500; L = 10;

% Spatial grid and grid spacing
r = linspace(0,L,N);
dr = r(2)-r(1);

% Initial condition
p0 = tanh(r)+sin(2*r).*exp(-0.5*r);
%p1 = m*tanh(r);

% Initialize the spatial parameters for simulation
T = 2; dt = 0.0001; time = 0:dt:T;

% Preallocate the solution array
phi = zeros(N, length(time));
phi(:, 1) = p0;
%phi(:, 2) = p1; % Set initial condition



function Lap = radial_laplacian(vec, r, dr)
    Nloc = numel(r);
    Lap = zeros(Nloc,1);
    Lap(1) = 2*(vec(2) - vec(1)) / dr^2;
    % interior points
    for i = 2:(Nloc-1)
        phi_rr = (vec(i+1) - 2*vec(i) + vec(i-1)) / dr^2;
        phi_r  = (vec(i+1) - vec(i-1)) / (2*dr);
        Lap(i) = phi_rr + (1 / r(i)) * phi_r;
    end
    Lap(end) = 0;
end




% Time-stepping loop for the simulation
for n = 1:length(time)-1
   phi(:,n+1) = phi(:,n) + (dt)*(radial_laplacian(phi(:,n),r,dr)+lambda/2*(m^2-phi(:,n).^2).*phi(:,n));
end

close all;

%plt = plot(r,phi(:,80));

%saveToGif(r,phi,"animated.gif",[0,L,min(phi(:,1))-0.1,max(phi(:,1))+0.1],100)
%animateVortex(L,r,phi,'hi.gif',200)

% figure;
% plot(r,phi(:,1),LineWidth=3)
% hold on;
% plot(r,phi(:,round(end/4)),LineWidth=3)
% plot(r,phi(:,round(2*end/4)),LineWidth=3)
% plot(r,phi(:,round(3*end/4)),LineWidth=3)
% plot(r,phi(:,end),LineWidth=3)
% axis([0,9.9,-1.5,2])
% plot(r,ones(length(r)),'--',LineWidth=2)
% % plot(x,tanh(gamma*(x-v*T/2*ones(size(x)))),'--')
% % plot(x,tanh(gamma*(x-v*T*ones(size(x)))),'--')
% legend('$t=0$','$t=T/4$','$t=T/2$','$t=3T/4$','$t=T$','$\phi=1$','Interpreter','latex','Location','best','FontSize',20)
% xlabel('$r$','Interpreter','latex','FontSize',24)
% ylabel('$\phi$','Interpreter','latex','FontSize',24)


figure;
vid = VideoWriter('nowind.mp4', 'MPEG-4');
vid.FrameRate = 30;
open(vid)
saveToGif(r,phi,vid,[0,L,-1.5,2],300)
close(vid)


figure;
vid = VideoWriter('nowind3d.mp4', 'MPEG-4');
vid.FrameRate = 30;
open(vid)
animateVortex(L,r,phi,vid,300)
close(vid)



function saveToGif(x,phi,v,axs,frames)
    plt = plot(x,phi(:,1),LineWidth=3);
    axis(axs)
    xlabel("$r$",Interpreter='latex',FontSize=14)
    ylabel("$\phi$",Interpreter='latex',FontSize=14)
    %title('Animation of Kink-Antikink Collision','FontSize',20)
    for i = 1:frames
        frame= getframe(gcf);
        %exportgraphics(gcf,name,'Append',true);
        writeVideo(v, frame.cdata);
        axis(axs)
        plt.YData = phi(:,round(i*end/frames));
        drawnow; 
    end
end




function animateVortex(L,r,phi,v,frames)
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
    axis([-10,10,-10,10,-1,1.5])
    for i = 1:frames
        axis([-10,10,-10,10,-1,2])
        frame= getframe(gcf);
        %exportgraphics(gcf,name,'Append',true);
        writeVideo(v, frame.cdata);
        phi_on_grid = interp1(r, phi(:,round(i*end/frames)), R, 'linear', 'extrap');
        Phi_xy = phi_on_grid .* exp(1i * Theta);
        plt.ZData = abs(Phi_xy);
        drawnow; 
    end
end

