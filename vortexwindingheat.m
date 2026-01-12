% Parameters
m=1;
lambda = 2;


% Number of gridpoints and domain size
N = 500; L = 20;

% Spatial grid and grid spacing
r = linspace(0,L,N);
dr = r(2)-r(1);

% Initial condition
p0 = tanh(r)+sin(2*r).*exp(-0.5*r) ;
%p0 = 1-exp(-r.^2);
%p1 = m*tanh(r);

% Initialize the spatial parameters for simulation
T = 2; dt = 0.00001; time = 0:dt:T;

% Preallocate the solution array
phi = zeros(N, length(time));
phi(:, 1) = p0;
%phi(:, 2) = p1; % Set initial condition


function Lap = radial_laplacian(vec, r, dr,N)
    Nloc = numel(r);
    Lap = zeros(Nloc,1);
    Lap(1) = 0;
    % interior points
    for i = 2:(Nloc-1)
        phi_rr = (vec(i+1) - 2*vec(i) + vec(i-1)) / dr^2;
        phi_r  = (vec(i+1) - vec(i-1)) / (2*dr);
        Lap(i) = phi_rr + (1 / r(i)) * phi_r-(N/r(i))^2*vec(i);
    end
    Lap(end) = 0;
end

figure;
axis([0,10,-1.5,2])
windings = 3;
xlabel('$r$','Interpreter','latex','FontSize',24)
ylabel('$\phi$','Interpreter','latex','FontSize',24)

for i=1:length(windings)
    winding = windings(i);
    for n = 1:length(time)-1
       phi(:,n+1) = phi(:,n)+ (dt)*(radial_laplacian(phi(:,n),r,dr,winding)+lambda/2*(m^2-phi(:,n).^2).*phi(:,n));
    end
    plot(r,phi(:,end),LineWidth=3)
    hold on;
end

% legend('$N=1$','$N=2$','$N=3$','$N=4$','$N=5$','$N=6$','$N=7$','$N=8$','Interpreter','latex','Location','best','FontSize',20)

%saveToGif(r,phi,"animated.gif",[0,L,-2,2],100)
% animateVortex(L,r,phi,'hi.gif',100,winding)
%plot(r,phi(:,4))


figure;
vid = VideoWriter('wind.mp4', 'MPEG-4');
vid.FrameRate = 30;
open(vid)
saveToGif(r,phi,vid,[0,L,-1.5,2],300)
close(vid)

% 
% figure;
% vid = VideoWriter('wind3d.mp4', 'MPEG-4');
% vid.FrameRate = 30;
% open(vid)
% animateVortex(L,r,phi,vid,300,3)
% close(vid)


% plot(r,phi(:,1),LineWidth=3)
% hold on;
% plot(r,phi(:,round(end/4)),LineWidth=3)
% plot(r,phi(:,round(2*end/4)),LineWidth=3)
% plot(r,phi(:,round(3*end/4)),LineWidth=3)


% plot(x,tanh(gamma*(x-v*T/2*ones(size(x)))),'--')
% plot(x,tanh(gamma*(x-v*T*ones(size(x)))),'--')
%legend('$t=0$','$t=T/4$','$t=T/2$','$t=3T/4$','$t=T$','Interpreter','latex','Location','best','FontSize',20)



function saveToGif(x,phi,v,axs,frames)
    plt = plot(x,phi(:,1),LineWidth=3);
    axis(axs)
    for i = 1:frames
        frame= getframe(gcf);
        %exportgraphics(gcf,name,'Append',true);
        writeVideo(v, frame.cdata);
        %exportgraphics(gcf,name,'Append',true);
        axis(axs)
        plt.YData = phi(:,round(i*end/frames)); % Update plot data for the current frame
        drawnow; % Update the figure window
        %pause(0.1); % Pause to control the frame rate
    end
end



function animateVortex(L,r,phi,v,frames,N)

    Nx = 400;
    Ny = 400;
    x = linspace(-L, L, Nx);
    y = linspace(-L, L, Ny);

    [X,Y] = meshgrid(x,y);
    R = sqrt(X.^2 + Y.^2);
    Theta = atan2(Y,X);

    phi_on_grid = interp1(r, phi(:,1), R, 'linear', 'extrap');
    Phi_xy = phi_on_grid .* exp(1i * N * Theta);

    amp = abs(Phi_xy);
    phase = angle(Phi_xy);
    amp_norm = amp / max(amp(:));
    phase(amp_norm < 0.1) = NaN;

    figure;
    plt = surf(X, Y, amp, phase, ...
        'EdgeColor', 'none', ...
        'FaceColor', 'interp');

    axis([-10 10 -10 10 0 1.5])
    axis equal
    colormap(hsv)
    clim([-pi pi])
    colorbar
    lighting phong
    camlight headlight

    for i = 1:frames
        frame= getframe(gcf);
        %exportgraphics(gcf,name,'Append',true);
        writeVideo(v, frame.cdata);

        idx = round(i * size(phi,2) / frames);

        phi_on_grid = interp1(r, phi(:,idx), R, 'linear', 'extrap');
        Phi_xy = phi_on_grid .* exp(1i * N * Theta);

        amp = abs(Phi_xy);
        phase = angle(Phi_xy);

        plt.ZData = amp;
        plt.CData = phase;

        drawnow;

    end
end

