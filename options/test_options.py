from .base_options import BaseOptions


class TestOptions(BaseOptions):
    def initialize(self, parser):
        parser = BaseOptions.initialize(self, parser)
        parser.add_argument('--image', type=str, required=True, help='input 3D NIfTI volume')
        parser.add_argument('--result', type=str, required=True, help='output pseudo-nucleus NIfTI volume')
        # parser.add_argument('--patch_size', default=[128, 128, 64], help='Size of the patches extracted from the image')

        parser.add_argument('--phase', type=str, default='test', help='test')
        parser.add_argument('--which_epoch', type=str, default='latest', help='which epoch to load? set to latest to use latest cached model')
        parser.add_argument("--stride_inplane", type=int, default=32, help="Stride size in 2D plane")
        parser.add_argument("--stride_layer", type=int, default=32, help="Stride size in z direction")
        parser.set_defaults(model='test')
        self.isTrain = False
        return parser
