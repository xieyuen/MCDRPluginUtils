from mcdreforged import AbstractNode, CommandSource, RequirementNotMet

from mputils.types.mcdr import ErrorHandler


def generate_req_autoregister(on_require_not_met: ErrorHandler, handled=True):
    def add_requirements[Node: AbstractNode](node: Node, permission: int, require_player: bool = False) -> Node:
        def require_callback(src: CommandSource) -> bool:
            if require_player and not src.is_player:
                return False
            if not src.has_permission(permission):
                return False
            return True

        node.requires(require_callback).on_error(
            RequirementNotMet, on_require_not_met, handled=handled
        )

        return node

    return add_requirements
