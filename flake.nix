{
  description = "A Python + Svelte fullstack project using uv and flake-parts";

  inputs = {
    flake-parts.url = "github:hercules-ci/flake-parts";
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    systems.url = "github:nix-systems/default";
  };

  outputs =
    inputs@{ flake-parts, nixpkgs, ... }:
    flake-parts.lib.mkFlake { inherit inputs; } {
      systems = import inputs.systems;

      perSystem =
        { pkgs, system, ... }:
        let
          inherit (nixpkgs) lib;
        in
        {
          devShells.default = pkgs.mkShell {
            name = "fullstack-dev";

            packages = with pkgs; [
              # Python
              python313
              uv
              gcc
              zlib

              # Node.js / Frontend
              nodejs_22
              pnpm

              # Tools
              just
            ];
            env = {
              VIRTUAL_ENV = "backend/.venv";
            }
            // lib.optionalAttrs pkgs.stdenv.isLinux {
              LD_LIBRARY_PATH = lib.makeLibraryPath [
                pkgs.pythonManylinuxPackages.manylinux1
                pkgs.stdenv.cc.cc
                pkgs.zstd
                pkgs.zlib
              ];
              PATH = "$PWD/backend/.venv/bin:$PATH";
            };
            shellHook = ''
              echo "Welcome to the fullstack dev shell!"
              echo ""
              echo "Setting up Python backend..."
              if [ -d backend ]; then
                if [ ! -d backend/.venv ]; then
                  (cd backend && uv venv)
                fi
                (cd backend && uv sync --all-extras)
                export PATH="$PWD/backend/.venv/bin:$PATH"
              fi

              echo ""
              echo "Setting up Svelte frontend..."
              if [ -d frontend ]; then
                (cd frontend && pnpm install)
              fi

              echo ""
              echo "Run 'just' to see available commands"
            '';
          };
        };
    };
}
